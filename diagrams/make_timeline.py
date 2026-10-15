#!/usr/bin/env python3
"""Regenerate diagrams/batch_timeline.svg from the energy model (mean August day, design array).
Run from the repository root:  python3 diagrams/make_timeline.py
"""
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.dirname(HERE))
import energy_model as em  # noqa: E402

SETPOINT, HOLD = 650.0, 2.0
kiln = em.Kiln(10.0)
pv = em.PVArray(em.MODULE, 3, 2)
r_elem = pv.r_mpp_stc() * 1.6
worst = em.PSH_NASA.index(min(em.PSH_NASA))
res = em.simulate_day(kiln, pv, r_elem, em.PSH_NASA[worst], worst, SETPOINT, HOLD, record=True)
tr = [row for row in res["trace"] if 6.0 <= row[0] <= 32.0]

W, H = 960, 520
x0, x1, y0, y1 = 70, 900, 60, 400
t_min, t_max = 6.0, 32.0
T_max = 800.0


def X(t):
    return x0 + (t - t_min) / (t_max - t_min) * (x1 - x0)


def Y(T):
    return y1 - T / T_max * (y1 - y0)


def path(idx, color, width=2.2, dash=""):
    pts = " ".join(f"{X(r[0]):.1f},{Y(r[idx]):.1f}" for r in tr)
    d = f' stroke-dasharray="{dash}"' if dash else ""
    return f'<polyline fill="none" stroke="{color}" stroke-width="{width}"{d} points="{pts}"/>'


# irradiance scaled to the same axis: 1000 W/m2 -> 800 C height
g_pts = " ".join(f"{X(r[0]):.1f},{Y(r[1] * 0.8):.1f}" for r in tr)
p_pts = " ".join(f"{X(r[0]):.1f},{Y(r[2] * 0.8 / 2.0):.1f}" for r in tr)  # 2 kW -> 800

svg = [f'<?xml version="1.0" encoding="UTF-8"?>',
       f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" font-family="Helvetica, Arial, sans-serif" font-size="12">',
       '<title>Batch timeline: temperatures, irradiance and heater power on a mean August day</title>',
       f'<rect width="{W}" height="{H}" fill="#fff"/>',
       '<text x="480" y="26" text-anchor="middle" font-size="17" font-weight="bold">One batch on a mean August day (worst month): model output, 3.3 kWp array, 10 kg bone, 650 C setpoint</text>',
       '<text x="480" y="44" text-anchor="middle" fill="#555">solar time on the x-axis; left axis temperature; irradiance and heater power drawn to the scales in the legend</text>']
# grid
for T in range(0, 801, 100):
    svg.append(f'<line x1="{x0}" y1="{Y(T):.1f}" x2="{x1}" y2="{Y(T):.1f}" stroke="#eee"/>')
    svg.append(f'<text x="{x0-8}" y="{Y(T)+4:.1f}" text-anchor="end">{T}</text>')
for t in range(6, 33, 2):
    svg.append(f'<line x1="{X(t):.1f}" y1="{y0}" x2="{X(t):.1f}" y2="{y1}" stroke="#eee"/>')
    svg.append(f'<text x="{X(t):.1f}" y="{y1+16}" text-anchor="middle">{t % 24:02d}:00</text>')
svg.append(f'<rect x="{x0}" y="{y0}" width="{x1-x0}" height="{y1-y0}" fill="none" stroke="#333"/>')
svg.append(f'<text x="{x0-50}" y="{(y0+y1)/2:.0f}" transform="rotate(-90 {x0-50} {(y0+y1)/2:.0f})" text-anchor="middle">temperature, C</text>')
svg.append(f'<text x="{(x0+x1)/2:.0f}" y="{y1+34}" text-anchor="middle">solar time (day 1 -> day 2)</text>')
# setpoint line
svg.append(f'<line x1="{x0}" y1="{Y(SETPOINT):.1f}" x2="{x1}" y2="{Y(SETPOINT):.1f}" stroke="#999" stroke-dasharray="6 4"/>')
svg.append(f'<text x="{x0+6}" y="{Y(SETPOINT)-4:.1f}" fill="#666">bone setpoint 650 C</text>')
svg.append(f'<line x1="{x0}" y1="{Y(100):.1f}" x2="{x1}" y2="{Y(100):.1f}" stroke="#c00" stroke-dasharray="2 4"/>')
svg.append(f'<text x="{x1-4}" y="{Y(100)-4:.1f}" text-anchor="end" fill="#c00">100 C: do not open above this</text>')
# series
svg.append(f'<polyline fill="none" stroke="#f0b400" stroke-width="2" points="{g_pts}"/>')
svg.append(f'<polyline fill="none" stroke="#2a9d8f" stroke-width="2" stroke-dasharray="5 3" points="{p_pts}"/>')
svg.append(path(3, "#d62828"))
svg.append(path(4, "#555"))
svg.append(path(6, "#1d3557", 2.6))
svg.append(path(7, "#888", 1.5, "3 3"))
# events
events = []
if res["t_reach"]:
    events.append((res["t_reach"], "bed centre at 630 C: hold timer starts"))
if res["heater_off"]:
    events.append((res["heater_off"], "heater off (hold complete)"))
    events.append((res["heater_off"] + 2.0, "cooling ports opened"))
if res["cool_to_100"]:
    events.append((res["heater_off"] + res["cool_to_100"], "retort below 100 C"))
for i, (t, label) in enumerate(events):
    svg.append(f'<line x1="{X(t):.1f}" y1="{y0}" x2="{X(t):.1f}" y2="{y1}" stroke="#333" stroke-dasharray="3 3"/>')
    hh, mm = int(t % 24), int(round((t % 1) * 60))
    anchor = "end" if X(t) > (x0 + x1) / 2 else "start"
    dx = -4 if anchor == "end" else 4
    svg.append(f'<text x="{X(t)+dx:.1f}" y="{y0+14+i*14}" text-anchor="{anchor}" fill="#333">{label} ({hh:02d}:{mm:02d})</text>')
# legend
lx, ly = 80, 440
items = [("#1d3557", "bone bed centre (TC2)", 2.6, ""), ("#d62828", "heater cavity (TC1)", 2.2, ""), ("#555", "retort wall", 2.2, ""),
         ("#888", "outer skin", 1.5, "3 3"), ("#f0b400", "irradiance (1000 W/m2 = 800 on axis)", 2, ""),
         ("#2a9d8f", "heater power (2 kW = 800 on axis)", 2, "5 3")]
for i, (c, lab, w, d) in enumerate(items):
    cx = lx + (i % 3) * 290
    cy = ly + (i // 3) * 22
    dd = f' stroke-dasharray="{d}"' if d else ""
    svg.append(f'<line x1="{cx}" y1="{cy}" x2="{cx+30}" y2="{cy}" stroke="{c}" stroke-width="{w}"{dd}/>')
    svg.append(f'<text x="{cx+38}" y="{cy+4}">{lab}</text>')
svg.append(f'<text x="80" y="{ly+52}" fill="#555">heater energy {res["e_heater"]:.1f} kWh; bed centre within 20 K of setpoint for {res["hold_done"]:.1f} h in total; '
           f'cavity peak {res["t_max_cavity"]:.0f} C; retort below 100 C {res["cool_to_100"]:.0f} h after heater-off.</text>')
svg.append('</svg>')
out = os.path.join(HERE, "batch_timeline.svg")
with open(out, "w") as f:
    f.write("\n".join(svg))
print("wrote", out)
