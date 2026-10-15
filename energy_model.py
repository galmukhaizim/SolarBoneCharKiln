#!/usr/bin/env python3
"""
Solar bone-char kiln: energy and PV sizing model (Tamale, Northern Ghana).

Pure Python 3, no third-party packages.  Run:   python3 energy_model.py
Options:  --setpoint 650  --hold 2.0  --bone 10  --mppt  --quiet  --csv out.csv

What it does
------------
1. Static energy budget for one batch: heat the bone (incl. water evaporation
   and pyrolysis), the steel retort and the insulation, plus conduction loss
   through the insulation during ramp and hold.
2. Transient simulation of a "design day": a 1-D radial finite-difference
   model (bone bed -> retort wall -> heater cavity -> ceramic-fibre insulation
   -> ambient) is driven by a PV array through a resistive element.  The PV
   array is modelled with a single-diode I-V curve so the loss from connecting
   panels DIRECTLY to a fixed resistance (no MPPT, no battery) is computed,
   not guessed.
3. PV sizing: finds the smallest 3-modules-in-series array that completes a
   batch on a mean day of the worst month (August), then evaluates every month.
4. Batches per month from REAL daily irradiance (NASA POWER, 2019-2024, point
   9.40 N 0.84 W): a day is usable if its daily irradiation exceeds the minimum
   the simulation needs in that month.
5. Scaling table for 5, 10, 20 and 40 kg batches.

Every constant below carries a tag [Sn] that points to sources.md.
Items marked UNVERIFIED are engineering estimates that a lab or supplier
datasheet must confirm before procurement.
"""

import argparse
import csv
import math
import os
import sys

# ---------------------------------------------------------------------------
# 1. ASSUMPTIONS AND CONSTANTS  (tags -> sources.md)
# ---------------------------------------------------------------------------

SITE = dict(name="Tamale, Northern Region, Ghana", lat=9.40, lon=-0.84)  # [S20]

# Monthly climatology, NASA POWER 2001-2025 at 9.40N 0.84W  [S20]
# ALLSKY_SFC_SW_DWN = global horizontal irradiation, kWh/m2/day (= peak sun hours)
PSH_NASA = [5.20, 5.42, 5.70, 5.86, 5.74, 5.17, 4.66, 4.46, 4.74, 5.51, 5.53, 5.21]
T2M_MEAN = [25.3, 28.6, 30.5, 29.9, 28.8, 27.3, 26.2, 26.0, 26.1, 26.8, 27.0, 25.3]  # degC
T2M_MAX = [38.9, 41.5, 42.2, 42.1, 40.6, 37.8, 37.3, 35.1, 33.6, 36.7, 38.0, 39.2]  # degC
# PVGIS-SARAH3 2015-2020 monthly horizontal irradiation, kWh/m2/day, for comparison [S21]
PSH_PVGIS = [6.27, 6.72, 6.54, 6.56, 6.16, 5.56, 4.93, 4.97, 5.15, 5.94, 6.19, 6.04]
MONTHS = ["Jan", "Feb", "Mar", "Apr", "May", "Jun", "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"]
DAYS_IN_MONTH = [31, 28, 31, 30, 31, 30, 31, 31, 30, 31, 30, 31]
DAILY_CSV = os.path.join(os.path.dirname(os.path.abspath(__file__)),
                         "data", "nasa_power_daily_tamale_2019_2024.csv")

# Soiling derate by month. Harmattan dust (Dec-Feb) cut PV output by 28.7 %
# over Nov-Feb without cleaning at Walewale, N. Ghana [S22].  We assume panels
# are wiped every week, halving that loss -> 0.85 in Dec-Feb, 0.95 otherwise
# (UNVERIFIED: cleaning frequency vs residual loss not measured on this site).
SOILING = [0.85, 0.85, 0.95, 0.95, 0.95, 0.95, 0.95, 0.95, 0.95, 0.95, 0.90, 0.85]
WIRING_DERATE = 0.97      # DC cable + connector + SSR on-state loss, engineering allowance [S23]
MPPT_EFF = 0.95           # typical DC-DC MPPT heater controller efficiency, UNVERIFIED [S24]
MAX_WORK_DAYS_PER_WEEK = 6  # operator availability, assumption

# PV module: LONGi Hi-MO 5 LR5-72HBD-550M (550 Wp) datasheet values (STC) [S25]
MODULE = dict(name="550 Wp mono PERC, 144 half-cells (LONGi LR5-72HBD-550M class)",
              Pmp=550.0, Voc=49.80, Isc=13.99, Vmp=41.95, Imp=13.12,
              gamma_P=-0.0034, beta_Voc=-0.00265, alpha_Isc=+0.0005,  # per K
              Ns_cells=72,     # 144 half-cells = 72 cells in series x 2 parallel
              NOCT=45.0)       # degC, typical for this module class [S25]

# Bone, as loaded (meat removed, sun-dried 1-2 weeks).  Fresh cow femur is
# ~14 % water, ~35 % ash, ~17 % protein, ~34 % fat [S10]; whole-bone literature
# puts hydroxyapatite at 60-70 wt % of (dry, defatted) bone [S11].  We assume
# sun-dried mixed cattle bone with most marrow fat drained:
BONE = dict(w_water=0.10,     # kg/kg  UNVERIFIED (field moisture after drying)
            w_organic=0.35,   # kg/kg  collagen + residual fat  UNVERIFIED
            w_mineral=0.55,   # kg/kg  hydroxyapatite + other ash
            fixed_carbon=0.25,  # fraction of organics that stays as carbon in the char, UNVERIFIED [S12]
            cp_mineral=0.90,  # kJ/kg/K mean 25-700 C; 0.755 at 25 C from calorimetry [S13], rising with T (UNVERIFIED mean)
            cp_organic=1.50,  # kJ/kg/K, proteins/fats, engineering value [S14]
            cp_water=4.18, L_water=2257.0,   # kJ/kg/K, kJ/kg [S14]
            cp_carbon=1.00,   # kJ/kg/K charcoal, engineering value [S14]
            h_pyrolysis=0.0,  # kJ/kg organics; net reaction heat assumed ~0, UNVERIFIED [S12]
            bulk_density=500.0,  # kg/m3 crushed bone 2-5 cm pieces, UNVERIFIED; CDN char granules are ~700 kg/m3 [S15]
            k_bed=0.30)       # W/m/K effective conductivity of packed bone bed, UNVERIFIED [S16]

STEEL = dict(rho=7850.0, cp=0.55)  # kg/m3, kJ/kg/K mean 25-700 C for mild steel [S14]

# Ceramic fibre blanket (alumina-silica), Morgan Cerablanket datasheet, ASTM C201 [S17]
#   k(W/m/K) vs mean temperature (C)
K_FIBRE = {
    128: [(200, 0.05), (400, 0.08), (600, 0.13), (800, 0.19), (1000, 0.27)],
    96:  [(200, 0.06), (400, 0.09), (600, 0.16), (800, 0.25), (1000, 0.36)],
    64:  [(200, 0.06), (400, 0.11), (600, 0.19), (800, 0.31), (1000, 0.45)],
}
CP_FIBRE = 1.13   # kJ/kg/K (0.27 Btu/lb/F, Kaowool / Durablanket S datasheets) [S18]
H_OUTER = 10.0    # W/m2/K combined natural convection + radiation at the outer skin (~40-60 C) [S19]
EPS_EFF = 0.70    # effective emissivity for radiation exchange oxidised steel <-> heater cavity [S19]
SIGMA = 5.670e-8

# Heater element: Kanthal A-1 (FeCrAl) [S26]
KANTHAL = dict(resistivity=1.45,   # ohm mm2 / m at 20 C
               Ct_hot=1.02,        # resistance factor at 600-700 C
               density=7100.0,     # kg/m3
               max_surface_load=2.5,  # W/cm2 design limit chosen below Kanthal's 3-4 W/cm2 for spirals at 1000 C furnace temp [S27]
               std_diam_mm=[2.0, 2.5, 3.0, 3.5, 4.0])

# Char use (for the impact line only)
CHAR_CAPACITY_MG_F_PER_G = 2.0   # CDN/Albertus et al. 2000 design value; lab SDC values 0.5-0.9 mg/g [S5][S6]
RAW_F_MG_L = 3.0                 # typical high-fluoride borehole in N. Ghana (1.7-4.0 mg/L Bongo) [S28]
TARGET_F_MG_L = 1.0              # treat to 1.0 so the blend stays below the WHO 1.5 mg/L guideline [S29]
DRINKING_L_PER_PERSON_DAY = 3.0  # drinking + cooking water passed through the filter, assumption


# ---------------------------------------------------------------------------
# 2. HELPERS
# ---------------------------------------------------------------------------

def interp(table, x):
    """Linear interpolation with flat extrapolation on a list of (x, y)."""
    if x <= table[0][0]:
        return table[0][1]
    if x >= table[-1][0]:
        return table[-1][1]
    for (x0, y0), (x1, y1) in zip(table, table[1:]):
        if x0 <= x <= x1:
            return y0 + (y1 - y0) * (x - x0) / (x1 - x0)
    return table[-1][1]


def day_length_hours(lat_deg, month_index):
    """Astronomical day length (h) at mid-month from solar declination."""
    doy = sum(DAYS_IN_MONTH[:month_index]) + 15
    decl = math.radians(23.44) * math.sin(2 * math.pi * (284 + doy) / 365.0)
    lat = math.radians(lat_deg)
    cos_h = -math.tan(lat) * math.tan(decl)
    cos_h = max(-1.0, min(1.0, cos_h))
    return 2 * math.degrees(math.acos(cos_h)) / 15.0


def irradiance_profile(psh, daylen_h):
    """Half-sine irradiance (W/m2) vs solar time (h) integrating to psh kWh/m2."""
    peak = psh * 1000.0 * math.pi / (2.0 * daylen_h)
    sunrise = 12.0 - daylen_h / 2.0

    def G(t):
        if t <= sunrise or t >= sunrise + daylen_h:
            return 0.0
        return peak * math.sin(math.pi * (t - sunrise) / daylen_h)
    return G, sunrise, peak


# ---------------------------------------------------------------------------
# 3. PV ARRAY MODEL (single diode, series resistance neglected)
# ---------------------------------------------------------------------------

class PVArray:
    def __init__(self, module, n_series, n_parallel):
        self.m = module
        self.ns = n_series
        self.np = n_parallel
        self.vt_stc = 8.617e-5 * 298.15      # kT/q at 25 C
        self.n_ideal = self._fit_ideality()

    # --- module-level I(V) at irradiance g (suns) and cell temperature Tc ---
    def _module_params(self, g, tc, n):
        m = self.m
        isc = m["Isc"] * g * (1 + m["alpha_Isc"] * (tc - 25.0))
        voc = m["Voc"] * (1 + m["beta_Voc"] * (tc - 25.0)) + \
            n * m["Ns_cells"] * self.vt_stc * math.log(max(g, 1e-6))
        vt = 8.617e-5 * (tc + 273.15)
        nvt = n * m["Ns_cells"] * vt
        i0 = isc / (math.exp(voc / nvt) - 1.0)
        return isc, i0, nvt, voc

    def _fit_ideality(self):
        """Choose the ideality factor so the STC maximum power equals Pmp."""
        lo, hi = 0.8, 3.5
        for _ in range(60):
            mid = 0.5 * (lo + hi)
            pm, _, _ = self._mpp_module(1.0, 25.0, mid)
            if pm > self.m["Pmp"]:
                lo = mid
            else:
                hi = mid
        return 0.5 * (lo + hi)

    def module_current(self, v, g, tc, n=None):
        n = n or self.n_ideal
        isc, i0, nvt, voc = self._module_params(g, tc, n)
        if v >= voc:
            return 0.0
        return max(0.0, isc - i0 * (math.exp(v / nvt) - 1.0))

    def _mpp_module(self, g, tc, n=None):
        n = n or self.n_ideal
        _, _, _, voc = self._module_params(g, tc, n)
        best = (0.0, 0.0, 0.0)
        steps = 60
        for k in range(steps + 1):
            v = voc * k / steps
            p = v * self.module_current(v, g, tc, n)
            if p > best[0]:
                best = (p, v, p / v if v else 0.0)
        return best

    # --- array level ---
    def p_stc(self):
        return self.m["Pmp"] * self.ns * self.np

    def mpp(self, g, tc):
        p, v, i = self._mpp_module(g, tc)
        return p * self.ns * self.np, v * self.ns, i * self.np

    def voc_array(self, g, tc):
        return self._module_params(g, tc, self.n_ideal)[3] * self.ns

    def power_into_resistance(self, r_load, g, tc):
        """Operating point of the array feeding a fixed resistance (no MPPT)."""
        if g <= 0.0:
            return 0.0, 0.0, 0.0
        v_oc = self.voc_array(g, tc)
        lo, hi = 0.0, v_oc
        for _ in range(60):
            v = 0.5 * (lo + hi)
            i_pv = self.np * self.module_current(v / self.ns, g, tc)
            i_load = v / r_load
            if i_pv > i_load:
                lo = v
            else:
                hi = v
        v = 0.5 * (lo + hi)
        i = v / r_load
        return v * i, v, i

    def r_mpp_stc(self):
        return (self.m["Vmp"] * self.ns) / (self.m["Imp"] * self.np)


def cell_temperature(t_amb, g_wm2, noct):
    return t_amb + (noct - 20.0) / 800.0 * g_wm2


# ---------------------------------------------------------------------------
# 4. KILN GEOMETRY AND THERMAL NETWORK
# ---------------------------------------------------------------------------

class Kiln:
    """Cylindrical retort inside a heater cavity inside ceramic-fibre insulation."""

    def __init__(self, bone_kg, retort_r_m=None, retort_h_m=None,
                 layers=((0.050, 128), (0.100, 64)), gap_m=0.030, wall_mm=3.0,
                 n_bed=4, n_per_layer=3):
        self.bone_kg = bone_kg
        vol = bone_kg / BONE["bulk_density"]          # m3 of bed, ~10 % headspace added below
        if retort_r_m is None:
            # keep height ~1.8 x diameter, cap radius at 0.175 m so the bed centre still heats
            r = (vol * 1.10 / (math.pi * 3.6)) ** (1.0 / 3.0)
            retort_r_m = min(max(r, 0.09), 0.175)
        if retort_h_m is None:
            retort_h_m = vol * 1.10 / (math.pi * retort_r_m ** 2)
        self.r_ret, self.h_ret = retort_r_m, retort_h_m
        self.wall = wall_mm / 1000.0
        self.gap = gap_m
        self.layers = list(layers)
        self.n_bed, self.n_per_layer = n_bed, n_per_layer

        # retort steel mass: shell + two ends + 30 % for flange, lid stiffening, vent stub
        a_shell = 2 * math.pi * self.r_ret * self.h_ret + 2 * math.pi * self.r_ret ** 2
        self.retort_kg = a_shell * self.wall * STEEL["rho"] * 1.30
        self.a_ret = 2 * math.pi * self.r_ret * self.h_ret + 2 * math.pi * self.r_ret ** 2
        self.cavity_kg_steel_eq = 3.0 + 0.5 * bone_kg / 10.0   # elements, supports, hot-face board (steel-equivalent)

        # insulation radial nodes (cylindrical shell + two end discs per node)
        self.r_hot = self.r_ret + self.gap
        self.h_cav = self.h_ret + 2 * self.gap
        self.ins_nodes = []   # (r_in, r_out, density, mass_kg)
        r = self.r_hot
        for thick, dens in self.layers:
            dr = thick / self.n_per_layer
            for _ in range(self.n_per_layer):
                r_o = r + dr
                v_side = math.pi * (r_o ** 2 - r ** 2) * self.h_cav
                v_ends = 2 * math.pi * r_o ** 2 * dr
                self.ins_nodes.append((r, r_o, dens, (v_side + v_ends) * dens))
                r = r_o
        self.r_out = r
        self.h_out = self.h_cav + 2 * (self.r_out - self.r_hot)
        self.a_out = 2 * math.pi * self.r_out * self.h_out + 2 * math.pi * self.r_out ** 2
        self.ins_kg = sum(n[3] for n in self.ins_nodes)
        self.ins_thickness = self.r_out - self.r_hot

    # ---- bed properties -----------------------------------------------------
    def cp_bone_eff(self, T):
        """Effective heat capacity kJ/kg(initial)/K including evaporation and volatile loss."""
        b = BONE
        cp = b["w_mineral"] * b["cp_mineral"]
        # water: sensible to 95 C, latent smeared over 95-135 C, gone above
        if T < 95:
            cp += b["w_water"] * b["cp_water"]
        elif T < 135:
            cp += b["w_water"] * b["L_water"] / 40.0
        # organics: present below 300 C, leave linearly 300-500 C, fixed carbon remains
        if T < 300:
            cp += b["w_organic"] * b["cp_organic"]
        elif T < 500:
            f = (500 - T) / 200.0
            cp += b["w_organic"] * (f * b["cp_organic"] + (1 - f) * b["fixed_carbon"] * b["cp_carbon"])
            cp += b["w_organic"] * (1 - b["fixed_carbon"]) * b["h_pyrolysis"] / 200.0
        else:
            cp += b["w_organic"] * b["fixed_carbon"] * b["cp_carbon"]
        return cp

    def static_budget(self, setpoint, hold_h, ramp_h):
        """Closed-form energy budget (kWh) for documentation and cross-check."""
        b = BONE
        m = self.bone_kg
        q_water = m * b["w_water"] * (b["cp_water"] * 75 + b["L_water"] + 2.0 * 200)   # vapour leaves ~300 C
        q_org = m * b["w_organic"] * (b["cp_organic"] * (400 - 25)) \
            + m * b["w_organic"] * b["fixed_carbon"] * b["cp_carbon"] * (setpoint - 400)
        q_min = m * b["w_mineral"] * b["cp_mineral"] * (setpoint - 25)
        q_ret = self.retort_kg * STEEL["cp"] * (setpoint + 30 - 25)
        q_cav = self.cavity_kg_steel_eq * STEEL["cp"] * (setpoint + 80 - 25)
        # insulation stored heat with a linear profile from hot face to skin
        t_hot = setpoint + 60
        q_ins = 0.0
        for (r_i, r_o, dens, kg) in self.ins_nodes:
            x = (0.5 * (r_i + r_o) - self.r_hot) / self.ins_thickness
            t_node = t_hot - x * (t_hot - 50.0)
            q_ins += kg * CP_FIBRE * (t_node - 30.0)
        p_loss_w = self.steady_loss_w(t_hot, 30.0)
        q_loss = p_loss_w * (hold_h + 0.5 * ramp_h) * 3.6  # kJ (ramp losses at ~half)
        kj = dict(bone_water=q_water, bone_organics=q_org, bone_mineral=q_min,
                  retort_steel=q_ret, heater_cavity=q_cav, insulation_stored=q_ins,
                  conduction_loss=q_loss)
        return {k: v / 3600.0 for k, v in kj.items()}, p_loss_w

    # ---- conductances --------------------------------------------------------
    def k_fibre(self, dens, t_mean):
        return interp(K_FIBRE[dens], t_mean)

    def g_ins(self, i, T):
        """Conductance W/K between insulation node i and i+1 (or ambient)."""
        r_i, r_o, dens, _ = self.ins_nodes[i]
        if i + 1 < len(self.ins_nodes):
            r_i2, r_o2, dens2, _ = self.ins_nodes[i + 1]
            r_a, r_b = 0.5 * (r_i + r_o), 0.5 * (r_i2 + r_o2)
            t_mean = 0.5 * (T[i] + T[i + 1])
            k = 0.5 * (self.k_fibre(dens, t_mean) + self.k_fibre(dens2, t_mean))
            g_side = 2 * math.pi * self.h_cav * k / math.log(r_b / r_a)
            g_end = 2 * k * math.pi * r_a ** 2 / (r_b - r_a)
            return g_side + g_end
        return H_OUTER * self.a_out

    def steady_loss_w(self, t_hot, t_amb):
        """Steady conduction loss through the insulation for a hot-face temperature."""
        n = len(self.ins_nodes)
        T = [t_hot - (t_hot - t_amb) * (i + 0.5) / n for i in range(n)]
        for _ in range(200):
            # hot face conductance to node 0
            r0, r0o, d0, _ = self.ins_nodes[0]
            r_a = 0.5 * (r0 + r0o)
            k0 = self.k_fibre(d0, 0.5 * (t_hot + T[0]))
            g_hot = 2 * math.pi * self.h_cav * k0 / math.log(r_a / r0) + 2 * k0 * math.pi * r0 ** 2 / (r_a - r0)
            Tn = T[:]
            for i in range(n):
                g_prev = g_hot if i == 0 else self.g_ins(i - 1, T)
                t_prev = t_hot if i == 0 else T[i - 1]
                g_next = self.g_ins(i, T)
                t_next = t_amb if i == n - 1 else T[i + 1]
                Tn[i] = (g_prev * t_prev + g_next * t_next) / (g_prev + g_next)
            T = Tn
        k0 = self.k_fibre(self.ins_nodes[0][2], 0.5 * (t_hot + T[0]))
        r0, r0o = self.ins_nodes[0][0], self.ins_nodes[0][1]
        r_a = 0.5 * (r0 + r0o)
        g_hot = 2 * math.pi * self.h_cav * k0 / math.log(r_a / r0) + 2 * k0 * math.pi * r0 ** 2 / (r_a - r0)
        return g_hot * (t_hot - T[0])


# ---------------------------------------------------------------------------
# 5. TRANSIENT DAY SIMULATION
# ---------------------------------------------------------------------------

def simulate_day(kiln, pv, r_elem, psh, month_index, setpoint, hold_h,
                 mppt=False, t_amb=None, dt=10.0, cavity_offset=60.0,
                 cavity_limit=900.0, start_g=150.0, record=False,
                 stop_after_hold=True, open_top_after_h=2.0):
    """
    Returns dict with: success, t_reach (h), hold_done (h), e_heater (kWh),
    e_pv_avail (kWh, at MPP), coupling (heater/MPP energy), t_max_cavity,
    t_bed_centre_max, cool_to_100 (h after heater off), trace (optional).
    Control: PID on the cavity thermocouple, setpoint = bone setpoint + offset,
    hard limit on cavity temperature; hold timer runs on the bed-centre
    thermocouple (>= setpoint - 20 K).  With stop_after_hold the operator (or a
    timer relay) switches the heater off once the hold is complete; with
    open_top_after_h the top insulation plug is removed that many hours after
    heater-off so the sealed retort can radiate to the sky and cool overnight.
    PV operating point is re-solved every 60 s (irradiance changes slowly).
    """
    daylen = day_length_hours(SITE["lat"], month_index)
    G, sunrise, _ = irradiance_profile(psh, daylen)
    if t_amb is None:
        t_amb = 0.5 * (T2M_MEAN[month_index] + T2M_MAX[month_index])
    derate = SOILING[month_index] * WIRING_DERATE

    # state: bed nodes (radial, inside-out), retort wall, cavity, insulation nodes
    nb = kiln.n_bed
    T_bed = [t_amb] * nb
    T_ret, T_cav = t_amb, t_amb
    T_ins = [t_amb] * len(kiln.ins_nodes)
    # bed node geometry
    r_edges = [kiln.r_ret * i / nb for i in range(nb + 1)]
    m_bed = [BONE["bulk_density"] * math.pi * (r_edges[i + 1] ** 2 - r_edges[i] ** 2) * kiln.h_ret
             for i in range(nb)]
    r_mid = [0.5 * (r_edges[i] + r_edges[i + 1]) for i in range(nb)]
    c_ret = kiln.retort_kg * STEEL["cp"] * 1000.0
    c_cav = kiln.cavity_kg_steel_eq * STEEL["cp"] * 1000.0 + 2.0 * CP_FIBRE * 1000.0
    c_ins = [kg * CP_FIBRE * 1000.0 for (_, _, _, kg) in kiln.ins_nodes]
    a_hot = 2 * math.pi * kiln.r_hot * kiln.h_cav + 2 * math.pi * kiln.r_hot ** 2

    t = sunrise
    heater_on_seen = False
    t_reach = None
    hold_done = 0.0
    e_heater = 0.0
    e_mpp = 0.0
    t_max_cav = t_amb
    t_bed_max = t_amb
    heater_off_time = None
    cool_to_100 = None
    trace = []
    integ = 0.0
    duty_prev = 0.0

    e_avail = 0.0
    pv_cache_t = -1.0
    p_mpp = p_avail = 0.0
    heater_done = False
    top_open = False
    t_end = 60.0   # simulate into the following days for the cooling curve
    while t < t_end:
        g = G(t % 24.0) if t < 24.0 else 0.0
        # ---- PV / heater power ----
        p_heat = 0.0
        if g >= start_g and not heater_done:
            if t - pv_cache_t >= 1.0 / 60.0:
                tc = cell_temperature(t_amb, g, MODULE["NOCT"])
                p_mpp, _, _ = pv.mpp(g / 1000.0, tc)
                p_mpp *= derate
                if mppt:
                    p_avail = p_mpp * MPPT_EFF
                else:
                    p_avail, _, _ = pv.power_into_resistance(r_elem, g / 1000.0, tc)
                    p_avail *= derate
                pv_cache_t = t
            # proportional band 20 K on the cavity TC, plus hard limit
            sp_cav = setpoint + cavity_offset
            duty = max(0.0, min(1.0, (sp_cav - T_cav) / 20.0))
            if T_cav >= cavity_limit:
                duty = 0.0
            p_heat = p_avail * duty
            if p_heat > 1.0:
                heater_on_seen = True
                heater_off_time = None
            e_mpp += p_mpp * dt / 3.6e6
            e_avail += p_avail * dt / 3.6e6
        else:
            if heater_on_seen and heater_off_time is None:
                heater_off_time = t
        if stop_after_hold and hold_done >= hold_h and not heater_done:
            heater_done = True
            heater_off_time = t
        e_heater += p_heat * dt / 3.6e6
        if heater_off_time is not None and not top_open and t >= heater_off_time + open_top_after_h:
            top_open = True

        # ---- heat flows ----
        Tk = lambda x: x + 273.15
        # cavity <-> retort (radiation, linearised)
        g_rad_cr = SIGMA * EPS_EFF * kiln.a_ret * (Tk(T_cav) ** 2 + Tk(T_ret) ** 2) * (Tk(T_cav) + Tk(T_ret))
        q_cr = g_rad_cr * (T_cav - T_ret)
        # cavity <-> insulation hot face (radiation + convection)
        g_rad_ci = SIGMA * EPS_EFF * a_hot * (Tk(T_cav) ** 2 + Tk(T_ins[0]) ** 2) * (Tk(T_cav) + Tk(T_ins[0])) + 5.0 * a_hot
        # hot face node is ins node 0; conduction from its surface to its centre
        r0, r0o, d0, _ = kiln.ins_nodes[0]
        k0 = kiln.k_fibre(d0, 0.5 * (T_cav + T_ins[0]))
        r_a = 0.5 * (r0 + r0o)
        g_cond0 = 2 * math.pi * kiln.h_cav * k0 / math.log(r_a / r0) + 2 * k0 * math.pi * r0 ** 2 / (r_a - r0)
        g_ci = 1.0 / (1.0 / g_rad_ci + 1.0 / g_cond0)
        q_ci = g_ci * (T_cav - T_ins[0])
        # retort wall -> outer bed node (contact + radiation inside, lumped)
        g_rb = 30.0 * (2 * math.pi * kiln.r_ret * kiln.h_ret)    # W/K, h~30 W/m2K effective wall-to-bed, UNVERIFIED
        q_rb = g_rb * (T_ret - T_bed[-1])
        # bed internal conduction
        q_bed = [0.0] * nb
        for i in range(nb - 1):
            g_b = 2 * math.pi * kiln.h_ret * BONE["k_bed"] / math.log(r_mid[i + 1] / max(r_mid[i], 1e-4))
            q = g_b * (T_bed[i + 1] - T_bed[i])
            q_bed[i] += q
            q_bed[i + 1] -= q
        q_bed[-1] += q_rb
        # insulation chain
        q_ins = [0.0] * len(T_ins)
        q_ins[0] += q_ci
        for i in range(len(T_ins)):
            g_n = kiln.g_ins(i, T_ins)
            t_next = t_amb if i == len(T_ins) - 1 else T_ins[i + 1]
            q = g_n * (T_ins[i] - t_next)
            q_ins[i] -= q
            if i + 1 < len(T_ins):
                q_ins[i + 1] += q

        # ---- open-top cooling (plug removed): retort lid radiates to the sky, cavity convects ----
        q_open_ret = q_open_cav = 0.0
        if top_open:
            # top and bottom cooling ports (150 mm dia) pulled: chimney draught through the heater gap
            # (h ~ 8 W/m2K on the retort shell, UNVERIFIED) plus radiation from the retort lid through the top port
            a_port = math.pi * 0.075 ** 2
            q_open_ret = SIGMA * 0.8 * a_port * (Tk(T_ret) ** 4 - Tk(t_amb) ** 4) + 8.0 * kiln.a_ret * (T_ret - t_amb)
            q_open_cav = 8.0 * (2 * math.pi * kiln.r_hot * kiln.h_cav) * (T_cav - t_amb)
        # ---- integrate ----
        for i in range(nb):
            c = m_bed[i] * kiln.cp_bone_eff(T_bed[i]) * 1000.0
            T_bed[i] += q_bed[i] * dt / c
        T_ret += (q_cr - q_rb - q_open_ret) * dt / c_ret
        T_cav += (p_heat - q_cr - q_ci - q_open_cav) * dt / c_cav
        for i in range(len(T_ins)):
            T_ins[i] += q_ins[i] * dt / c_ins[i]

        t_max_cav = max(t_max_cav, T_cav)
        t_bed_max = max(t_bed_max, T_bed[0])
        if t < 24.0:
            if T_bed[0] >= setpoint - 20.0:
                if t_reach is None:
                    t_reach = t
                hold_done += dt / 3600.0
        if heater_off_time is not None and cool_to_100 is None and T_bed[0] <= 100.0 and T_ret <= 100.0:
            cool_to_100 = t - heater_off_time
        if record and (int(round(t * 3600)) % 1800) < dt:
            trace.append((t, g, p_heat, T_cav, T_ret, T_bed[-1], T_bed[0], T_ins[-1]))
        if cool_to_100 is not None and not record:
            break
        t += dt / 3600.0

    return dict(success=hold_done >= hold_h, t_reach=t_reach, hold_done=hold_done,
                e_heater=e_heater, e_pv_mpp=e_mpp, e_pv_avail=e_avail,
                coupling=(e_avail / e_mpp if e_mpp else 0.0),
                utilisation=(e_heater / e_mpp if e_mpp else 0.0),
                t_max_cavity=t_max_cav, t_bed_centre_max=t_bed_max,
                heater_off=heater_off_time, cool_to_100=cool_to_100, trace=trace)


def min_psh_for_success(kiln, pv, r_elem, month_index, setpoint, hold_h, mppt=False):
    """Smallest daily irradiation (kWh/m2) on a half-sine day that completes the batch."""
    lo, hi = 1.5, 9.0
    if not simulate_day(kiln, pv, r_elem, hi, month_index, setpoint, hold_h, mppt)["success"]:
        return None
    for _ in range(8):
        mid = 0.5 * (lo + hi)
        if simulate_day(kiln, pv, r_elem, mid, month_index, setpoint, hold_h, mppt)["success"]:
            hi = mid
        else:
            lo = mid
    return hi


# ---------------------------------------------------------------------------
# 6. ELEMENT WIRE DESIGN
# ---------------------------------------------------------------------------

def design_element(r_ohm_hot, p_design_w):
    """Pick the thinnest standard Kanthal A-1 wire that keeps surface load under the limit."""
    r_cold = r_ohm_hot / KANTHAL["Ct_hot"]
    rows = []
    for d in KANTHAL["std_diam_mm"]:
        area = math.pi * (d / 2) ** 2                    # mm2
        ohm_per_m = KANTHAL["resistivity"] / area
        length = r_cold / ohm_per_m                      # m
        surface_cm2 = math.pi * d / 10.0 * length * 100.0
        load = p_design_w / surface_cm2
        mass = area * 1e-6 * length * KANTHAL["density"]
        rows.append(dict(d=d, length=length, load=load, mass=mass))
    for row in rows:
        if row["load"] <= KANTHAL["max_surface_load"]:
            return row, rows
    return rows[-1], rows


# ---------------------------------------------------------------------------
# 7. DAILY DATA
# ---------------------------------------------------------------------------

def load_daily():
    if not os.path.exists(DAILY_CSV):
        return None
    with open(DAILY_CSV) as f:
        lines = f.read().splitlines()
    start = [i for i, l in enumerate(lines) if l.startswith("YEAR")]
    if not start:
        return None
    by_month = {m: [] for m in range(12)}
    for row in csv.DictReader(lines[start[0]:]):
        v = float(row["ALLSKY_SFC_SW_DWN"])
        if v >= 0:
            by_month[int(row["MO"]) - 1].append(v)
    return by_month


# ---------------------------------------------------------------------------
# 8. MAIN
# ---------------------------------------------------------------------------

def fmt_table(headers, rows, aligns=None):
    widths = [max(len(str(h)), *(len(str(r[i])) for r in rows)) for i, h in enumerate(headers)]
    aligns = aligns or [">"] * len(headers)
    out = ["| " + " | ".join(f"{h:{a}{w}}" for h, a, w in zip(headers, aligns, widths)) + " |",
           "|" + "|".join("-" * (w + 2) for w in widths) + "|"]
    for r in rows:
        out.append("| " + " | ".join(f"{str(c):{a}{w}}" for c, a, w in zip(r, aligns, widths)) + " |")
    return "\n".join(out)


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--setpoint", type=float, default=650.0, help="bone (bed centre) temperature target, degC")
    ap.add_argument("--hold", type=float, default=2.0, help="hold time at setpoint, hours (bed centre)")
    ap.add_argument("--bone", type=float, default=10.0, help="bone per batch, kg as loaded")
    ap.add_argument("--series", type=int, default=0, help="force this many modules in series per string (0 = try 2, 3, 4)")
    ap.add_argument("--mppt", action="store_true", help="assume an MPPT DC-DC heater controller instead of direct coupling")
    ap.add_argument("--csv", help="write the monthly table to this CSV file")
    ap.add_argument("--quiet", action="store_true")
    args = ap.parse_args()

    setpoint, hold_h, bone_kg = args.setpoint, args.hold, args.bone
    P = print if not args.quiet else (lambda *a, **k: None)

    kiln = Kiln(bone_kg)
    P("=" * 78)
    P(f"SOLAR BONE-CHAR KILN ENERGY MODEL  --  {SITE['name']} ({SITE['lat']} N, {-SITE['lon']} W)")
    P("=" * 78)
    P(f"Batch: {bone_kg:.0f} kg bone | bone setpoint {setpoint:.0f} C at bed centre | hold {hold_h:.1f} h "
      f"| control: {'MPPT DC-DC' if args.mppt else 'PV direct + SSR chopper'}")
    P()
    P("KILN GEOMETRY (derived from batch size)")
    P(f"  retort: inner dia {2*kiln.r_ret*1000:.0f} mm x {kiln.h_ret*1000:.0f} mm tall, "
      f"{kiln.wall*1000:.0f} mm steel, mass {kiln.retort_kg:.1f} kg, bed volume {bone_kg/BONE['bulk_density']*1000:.0f} L")
    P(f"  heater gap {kiln.gap*1000:.0f} mm; insulation " +
      " + ".join(f"{t*1000:.0f} mm @ {d} kg/m3" for t, d in kiln.layers) +
      f" = {kiln.ins_thickness*1000:.0f} mm, {kiln.ins_kg:.1f} kg fibre")
    P(f"  outer shell: dia {2*kiln.r_out*1000:.0f} mm x {kiln.h_out*1000:.0f} mm (fits inside a 200 L drum: 572 x 851 mm)")
    P()

    # ---- static budget ----
    ramp_guess = 2.5
    budget, p_loss = kiln.static_budget(setpoint, hold_h, ramp_guess)
    tot = sum(budget.values())
    P(f"STATIC ENERGY BUDGET PER BATCH (closed form, hold {hold_h:.1f} h, ramp ~{ramp_guess:.1f} h)")
    rows = [(k.replace('_', ' '), f"{v:.2f}", f"{100*v/tot:.0f} %") for k, v in budget.items()]
    rows.append(("TOTAL", f"{tot:.2f}", "100 %"))
    P(fmt_table(["item", "kWh", "share"], rows, ["<", ">", ">"]))
    P(f"  steady conduction loss at hot face {setpoint+60:.0f} C: {p_loss:.0f} W")
    P()

    # ---- array sizing: smallest array that completes the batch on the mean August day ----
    worst = PSH_NASA.index(min(PSH_NASA))
    best = PSH_NASA.index(max(PSH_NASA))
    combos = [(2, 2), (3, 2), (2, 3), (4, 2), (3, 3), (2, 5), (4, 3), (3, 4)]
    if args.series:
        combos = [(args.series, n) for n in range(1, 8)]
    combos.sort(key=lambda c: (c[0] * c[1], abs(c[0] - 3)))
    chosen = None
    candidates = []
    for n_ser, n_par in combos:
        pv = PVArray(MODULE, n_ser, n_par)
        # choose element resistance that maximises heater energy on the worst design day (direct coupling)
        r_stc = pv.r_mpp_stc()
        sweep = []
        for f in (1.0, 1.2, 1.4, 1.6, 1.8, 2.0):
            e = simulate_day(kiln, pv, r_stc * f, PSH_NASA[worst], worst, setpoint, hold_h, args.mppt,
                             stop_after_hold=False)["e_heater"]
            sweep.append((f, e))
        e_best = max(e for _, e in sweep)
        best_r = r_stc * min(f for f, e in sweep if e >= 0.97 * e_best)
        res = simulate_day(kiln, pv, best_r, PSH_NASA[worst], worst, setpoint, hold_h, args.mppt)
        res["sweep"] = sweep
        res_best = simulate_day(kiln, pv, best_r, PSH_NASA[best], best, setpoint, hold_h, args.mppt)
        candidates.append((n_ser, n_par, pv, best_r, res, res_best))
        if res["success"] and chosen is None:
            chosen = (n_ser, n_par, pv, best_r)
        if chosen and n_ser * n_par > chosen[0] * chosen[1] + 1:
            break

    P(f"PV ARRAY SIZING  (candidate arrays of {MODULE['Pmp']:.0f} Wp modules; module: {MODULE['name']})")
    rows = []
    for n_ser, n_par, pv, r, res, res_b in candidates:
        rows.append((f"{n_ser}s{n_par}p", f"{n_ser*n_par}", f"{pv.p_stc()/1000:.2f}",
                     f"{MODULE['Vmp']*n_ser:.0f} V / {MODULE['Imp']*n_par:.0f} A",
                     f"{MODULE['Voc']*n_ser*(1+MODULE['beta_Voc']*(10-25)):.0f} V",
                     f"{r:.2f}",
                     "yes" if res["success"] else "NO",
                     f"{res['hold_done']:.1f}", f"{res['e_heater']:.1f}",
                     "yes" if res_b["success"] else "NO", f"{res_b['hold_done']:.1f}"))
    P(fmt_table(["array", "modules", "kWp", "Vmp / Imp (STC)", "Voc cold", "R elem ohm",
                 f"{MONTHS[worst]} mean day OK?", "hold h", "kWh in",
                 f"{MONTHS[best]} mean day OK?", "hold h"], rows,
                ["<", ">", ">", ">", ">", ">", ">", ">", ">", ">", ">"]))
    if chosen is None:
        P("No candidate array completes the batch in the worst month; reduce --bone or --setpoint.")
        sys.exit(1)
    n_ser, n_par, pv, r_elem = chosen
    P(f"-> DESIGN ARRAY: {n_ser}s{n_par}p = {n_ser*n_par} modules = {pv.p_stc()/1000:.2f} kWp, "
      f"element {r_elem:.2f} ohm (hot)  [Rmpp at STC = {pv.r_mpp_stc():.2f} ohm; a higher R suits the hazy, hot days that size the system]")
    P(f"   string Voc (STC) {MODULE['Voc']*n_ser:.0f} V, cold-morning Voc (10 C) "
      f"{MODULE['Voc']*n_ser*(1+MODULE['beta_Voc']*(10-25)):.0f} V  -> SSR, contactor and isolator must be rated above this")
    P("   'hold h' = hours the bed centre spends within 20 K of setpoint, including the coast after the heater stops at 2.0 h of hold.")
    P()
    # element resistance sensitivity for the chosen array
    res_c = [c for c in candidates if c[0] == n_ser and c[1] == n_par][0][4]
    P(f"ELEMENT RESISTANCE CHOICE for {n_ser}s{n_par}p (fixed resistance, no MPPT): energy the element can take on the mean {MONTHS[worst]} day")
    rows = []
    for f, e in res_c["sweep"]:
        r = pv.r_mpp_stc() * f
        p_full, v_full, i_full = pv.power_into_resistance(r, 1.0, cell_temperature(30.0, 1000.0, MODULE["NOCT"]))
        p_mpp_full, _, _ = pv.mpp(1.0, cell_temperature(30.0, 1000.0, MODULE["NOCT"]))
        p_haze, _, _ = pv.power_into_resistance(r, 0.5, cell_temperature(30.0, 500.0, MODULE["NOCT"]))
        p_mpp_haze, _, _ = pv.mpp(0.5, cell_temperature(30.0, 500.0, MODULE["NOCT"]))
        rows.append((f"{f:.1f}", f"{r:.2f}", f"{e:.1f}", f"{p_full:.0f} ({100*p_full/p_mpp_full:.0f} %)",
                     f"{v_full:.0f} V / {i_full:.1f} A", f"{p_haze:.0f} ({100*p_haze/p_mpp_haze:.0f} %)",
                     "<- chosen" if abs(r - r_elem) < 1e-6 else ""))
    P(fmt_table(["R / Rmpp(STC)", "R ohm", f"kWh on {MONTHS[worst]} day", "P at 1000 W/m2, 30 C amb (vs MPP)",
                 "V / I at 1000 W/m2", "P at 500 W/m2 (vs MPP)", ""], rows, [">", ">", ">", ">", ">", ">", "<"]))
    P("  A resistance above Rmpp(STC) matches the array better on the hazy, hot days that size the system; at full sun the")
    P("  element then runs below MPP, which does not matter because the controller would throttle it anyway.")
    P()

    # ---- design-day detail for the chosen array ----
    P(f"DESIGN-DAY SIMULATION, chosen array, mean day of each month (half-sine irradiance = monthly PSH)")
    daily = load_daily()
    rows = []
    csv_rows = []
    tot_batches = 0.0
    tot_char = 0.0
    char_per_batch = bone_kg * (BONE["w_mineral"] + BONE["w_organic"] * BONE["fixed_carbon"])
    for m in range(12):
        res = simulate_day(kiln, pv, r_elem, PSH_NASA[m], m, setpoint, hold_h, args.mppt)
        psh_min = min_psh_for_success(kiln, pv, r_elem, m, setpoint, hold_h, args.mppt)
        if daily and psh_min is not None and daily[m]:
            frac = sum(1 for v in daily[m] if v >= psh_min) / len(daily[m])
        elif psh_min is None:
            frac = 0.0
        else:
            frac = 1.0 if PSH_NASA[m] >= psh_min else 0.0
        solar_days = frac * DAYS_IN_MONTH[m]
        batches = min(solar_days, DAYS_IN_MONTH[m] * MAX_WORK_DAYS_PER_WEEK / 7.0)
        tot_batches += batches
        tot_char += batches * char_per_batch
        rows.append((MONTHS[m], f"{PSH_NASA[m]:.2f}", f"{PSH_PVGIS[m]:.2f}", f"{SOILING[m]:.2f}",
                     f"{res['t_reach']:.1f}" if res["t_reach"] else "--",
                     f"{res['hold_done']:.1f}", "yes" if res["success"] else "NO",
                     f"{res['e_heater']:.1f}", f"{100*res['coupling']:.0f} %", f"{100*res['utilisation']:.0f} %",
                     f"{res['t_max_cavity']:.0f}",
                     f"{psh_min:.2f}" if psh_min else ">9",
                     f"{100*frac:.0f} %", f"{batches:.0f}"))
        csv_rows.append(dict(month=MONTHS[m], psh_nasa=PSH_NASA[m], psh_pvgis=PSH_PVGIS[m], soiling=SOILING[m],
                             t_reach_h=res["t_reach"], hold_h=res["hold_done"], success=res["success"],
                             kwh_heater=res["e_heater"], coupling=res["coupling"], t_max_cavity=res["t_max_cavity"],
                             psh_min=psh_min, frac_days=frac, batches=batches))
    P(fmt_table(["month", "PSH NASA", "PSH PVGIS", "soil", "reach (h)", "hold total (h)", "batch OK",
                 "kWh heater", "couple", "used", "cav max C", "PSH min", "days OK", "batches"],
                rows, ["<"] + [">"] * 13))
    P("  PSH = kWh/m2/day horizontal. 'reach' = solar time when bed centre first reaches setpoint-20 K.")
    P("  'couple' = energy the fixed-resistance element can draw / energy at the array's maximum power point (direct-coupling efficiency).")
    P("  'used' = heater energy / MPP energy: the rest is thrown away once the cavity is at setpoint or the hold is complete.")
    P("  'PSH min' = smallest daily irradiation that still completes the batch; 'days OK' = share of real days")
    P(f"  2019-2024 (NASA POWER daily) above it; 'batches' capped at {MAX_WORK_DAYS_PER_WEEK} working days/week.")
    P()
    P(f"ANNUAL: ~{tot_batches:.0f} batches/yr, ~{tot_char:.0f} kg bone char/yr "
      f"({char_per_batch:.1f} kg char per batch = {100*char_per_batch/bone_kg:.0f} % of bone mass, cf. 62 % charred-whole-bone yield reported by Jacobsen & Dahi [S12])")
    litres_per_kg = CHAR_CAPACITY_MG_F_PER_G * 1000.0 / (RAW_F_MG_L - TARGET_F_MG_L)
    P(f"IMPACT (design capacity {CHAR_CAPACITY_MG_F_PER_G} mg F/g, raw {RAW_F_MG_L} mg/L -> {TARGET_F_MG_L} mg/L): "
      f"{litres_per_kg:.0f} L/kg char -> {char_per_batch*litres_per_kg:.0f} L per batch "
      f"-> one batch supplies {char_per_batch*litres_per_kg/DRINKING_L_PER_PERSON_DAY/30:.0f} people for a month at {DRINKING_L_PER_PERSON_DAY:.0f} L/person/day")
    P("  (field capacities of 0.5-1 mg/g would halve or quarter this; lab testing required, see open questions)")
    P()

    # ---- trace of the worst-month design day ----
    res = simulate_day(kiln, pv, r_elem, PSH_NASA[worst], worst, setpoint, hold_h, args.mppt, record=True)
    P(f"TEMPERATURE TRACE, mean {MONTHS[worst]} day (worst month), every 30 min (solar time)")
    rows = [(f"{t:5.1f}", f"{g:4.0f}", f"{p:5.0f}", f"{tc:5.0f}", f"{tr:5.0f}", f"{tbo:5.0f}", f"{tbc:5.0f}", f"{ts:4.0f}")
            for (t, g, p, tc, tr, tbo, tbc, ts) in res["trace"] if 6.5 <= t <= 22]
    P(fmt_table(["time h", "G W/m2", "P elem W", "cavity C", "retort C", "bed edge C", "bed centre C", "skin C"], rows))
    if res["cool_to_100"] is not None:
        P(f"  heater off at {res['heater_off']:.1f} h solar time; cooling ports opened 2 h later; retort and char below 100 C "
          f"{res['cool_to_100']:.0f} h after heater-off (about {(res['heater_off']+res['cool_to_100'])%24:.0f}:00 next day)")
    else:
        P(f"  heater off at {res['heater_off']:.1f} h; retort still above 100 C 40 h later -> cooling arrangement inadequate")
    res_closed = simulate_day(kiln, pv, r_elem, PSH_NASA[worst], worst, setpoint, hold_h, args.mppt, open_top_after_h=1e9)
    closed_txt = ("more than 40 h" if res_closed['cool_to_100'] is None else f"{res_closed['cool_to_100']:.0f} h")
    P(f"  for comparison, with the cooling ports closed the retort takes {closed_txt} to drop below 100 C "
      f"-> a batch every day would be impossible; the cooling ports are a required feature.")
    P("  -> open the retort only the next morning after checking the retort thermocouple reads below 60 C.")
    P()

    # ---- element design ----
    p_design = 1.10 * pv.power_into_resistance(r_elem, 1.1, 25.0)[0]   # 1100 W/m2 cloud-edge peak, cool cells, +10 %
    pick, allrows = design_element(r_elem, p_design)
    P(f"HEATING ELEMENT (Kanthal A-1, total {r_elem:.2f} ohm hot, design power {p_design:.0f} W = worst-case element power +10 %)")
    rows = [(f"{r['d']:.1f}", f"{r['length']:.1f}", f"{r['load']:.2f}", f"{r['mass']:.2f}",
             "<- choose" if r is pick else ("ok" if r['load'] <= KANTHAL['max_surface_load'] else "too hot")) for r in allrows]
    P(fmt_table(["wire dia mm", "length m", "surface load W/cm2", "mass kg", ""], rows, [">", ">", ">", ">", "<"]))
    P(f"  Limit used: {KANTHAL['max_surface_load']} W/cm2 (Kanthal gives 3-4 W/cm2 for spirals at 1000 C furnace temperature [S27]).")
    P(f"  Split into two equal coils in series (top and bottom halves of the cavity) so one spare coil fits any position.")
    i_max = MODULE["Isc"] * n_par * 1.25
    P(f"  Switching: array Isc {MODULE['Isc']*n_par:.1f} A -> SSR, fuse and contactor sized for >= {i_max:.0f} A and >= "
      f"{1.2*MODULE['Voc']*n_ser*(1+MODULE['beta_Voc']*(10-25)):.0f} V DC (1.25 x Isc, 1.2 x cold Voc).")
    P()

    # ---- MPPT vs direct comparison on the same array ----
    e_dir = simulate_day(kiln, pv, r_elem, PSH_NASA[worst], worst, setpoint, hold_h, False)
    e_mp = simulate_day(kiln, pv, r_elem, PSH_NASA[worst], worst, setpoint, hold_h, True)
    P(f"DIRECT COUPLING vs MPPT, same array, mean {MONTHS[worst]} day:")
    P(f"  direct: heater {e_dir['e_heater']:.1f} kWh ({100*e_dir['coupling']:.0f} % of MPP energy), hold {e_dir['hold_done']:.1f} h")
    P(f"  MPPT  : heater {e_mp['e_heater']:.1f} kWh ({100*e_mp['coupling']:.0f} % of MPP energy), hold {e_mp['hold_done']:.1f} h")
    P("  (the chopper controller throttles the heater once the cavity is at setpoint, so both cases are capped by demand)")
    P()

    # ---- scaling ----
    P("SCALING (same insulation build-up, smallest array that passes the mean August day, 2 h hold)")
    rows = []
    for kg in (5.0, 10.0, 20.0, 40.0):
        k2 = Kiln(kg)
        b2, pl2 = k2.static_budget(setpoint, hold_h, ramp_guess)
        found = None
        for nser, npar in sorted([(2, 2), (3, 2), (2, 3), (4, 2), (3, 3), (4, 3), (3, 4), (4, 4), (3, 5), (4, 5), (4, 6)],
                                 key=lambda c: c[0] * c[1]):
            pv2 = PVArray(MODULE, nser, npar)
            r2 = pv2.r_mpp_stc() * 1.45
            r = simulate_day(k2, pv2, r2, PSH_NASA[worst], worst, setpoint, hold_h, args.mppt)
            if r["success"]:
                found = (f"{nser}s{npar}p", pv2, r)
                break
        char2 = kg * (BONE["w_mineral"] + BONE["w_organic"] * BONE["fixed_carbon"])
        if found:
            label, pv2, r = found
            rows.append((f"{kg:.0f}", f"{2*k2.r_ret*1000:.0f} x {k2.h_ret*1000:.0f}", f"{sum(b2.values()):.1f}",
                         f"{pl2:.0f}", label, f"{pv2.p_stc()/1000:.1f}",
                         f"{r['e_heater']:.1f}", f"{r['e_heater']/char2:.2f}"))
        else:
            rows.append((f"{kg:.0f}", f"{2*k2.r_ret*1000:.0f} x {k2.h_ret*1000:.0f}", f"{sum(b2.values()):.1f}",
                         f"{pl2:.0f}", "none<=24 mod", "--", "--", "--"))
    P(fmt_table(["bone kg", "retort mm", "static kWh", "loss W", "array", "kWp", "kWh/batch (Aug)", "kWh per kg char"],
                rows, [">", ">", ">", ">", ">", ">", ">", ">"]))
    P("  Larger batches are more energy-efficient per kg because insulation loss and stored heat grow slower than the load.")
    P("  Above ~20 kg the bed centre lags badly (packed bone conducts poorly); use two retorts or an annular retort instead.")
    P()

    if args.csv:
        with open(args.csv, "w", newline="") as f:
            w = csv.DictWriter(f, fieldnames=list(csv_rows[0].keys()))
            w.writeheader()
            w.writerows(csv_rows)
        P(f"monthly table written to {args.csv}")

    P("ASSUMPTION TAGS [Sn] are resolved in sources.md. Items marked UNVERIFIED must be confirmed before procurement.")


if __name__ == "__main__":
    main()
