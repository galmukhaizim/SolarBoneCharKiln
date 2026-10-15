# Solar bone-char kiln for fluoride removal: paper design

A small, solar-PV-powered electric kiln that turns cattle bone into bone char for defluoridating drinking water, designed for a rural village near Tamale, Northern Ghana. **This is a concept design for engineering review, not build instructions.** The char filter itself is a plain gravity bucket filter and needs no power; only the kiln uses electricity.

## Files

| File | Contents |
|---|---|
| [design.md](design.md) | Concept, how a batch works, labelled diagrams, the reasoning behind every choice, what the literature says about charring temperature, scaling, open questions |
| [energy_model.py](energy_model.py) | Pure-Python model: energy per batch, insulation loss, PV sizing from real Tamale solar data, batches per month, element design, direct-coupling vs MPPT, scaling. `python3 energy_model.py` (about 35 s) |
| [energy_model_output.md](energy_model_output.md) | Recorded output for the 650 °C design case and a 500 °C comparison |
| [bom.md](bom.md) | Bill of materials with indicative prices, Ghana-sourced vs imported, wear parts |
| [safety.md](safety.md) | Burns and fire, high-current DC, pyrolysis gas, hot char, sealed-vessel rules, who supervises, test plan |
| [maintenance.md](maintenance.md) | What breaks, how often, how a trained local person checks and replaces it |
| [sources.md](sources.md) | Every number with its citation and verification status; list of UNVERIFIED items |
| `diagrams/` | SVG drawings: kiln cross-section, electrical schematic, process flow, batch timeline (generated from the model by `diagrams/make_timeline.py`) |
| `data/` | NASA POWER monthly climatology and 2019–2024 daily irradiance for 9.40 N 0.84 W; PVGIS SARAH3 monthly data |

## Summary

**Concept.** 10 kg of sun-dried cattle bone in a sealed 250 × 450 mm steel retort, inside a Kanthal-coil heater chamber wrapped in 150 mm of ceramic fibre in a 200 L drum. Six 550 W PV modules (3 in series × 2 strings, 3.3 kWp) feed the coils directly through a DC solid-state relay chopped by a PID controller. No inverter, no battery in the heating circuit; a 12 V 7 Ah battery with its own 20 W panel runs only the controllers. Pyrolysis gas leaves through one open vent and is flared. Two cooling ports let the kiln cool overnight; char is unloaded the next morning.

| Result | Value |
|---|---|
| Estimated PV size | **3.3 kWp (6 × 550 W)** for a 650 °C setpoint; 2.2 kWp (4 modules) if the lab settles on ~500 °C |
| Energy per 10 kg batch | ~7.6 kWh at 650 °C (~5.9 kWh at 500 °C); steady insulation loss ~460 W |
| Batches per month | **24–27** (one per working day; only 78 % of August days are sunny enough, 99–100 % in Nov–Jan) |
| Char output | ~6.4 kg per batch, ~2 t per year; at the CDN design capacity of 2 mg F/g one batch treats ~6,000 L of 3 mg/L water |
| Capital cost | **US$2,900–5,900 (GHS 34,000–70,000)** including PV, kiln, controls, site, tools and freight |
| Recurring cost | ~US$400–850 per year (bone, coils, thermocouples, retort, SSR) |

**Top 3 risks**

1. **Char quality: the right temperature is not settled.** Field practice (CDN, Dahi) favours 400–500 °C with short holds; sealed-retort lab studies find 550–700 °C; muffle-furnace studies find 350 °C. The kiln is built to reach 650 °C, but the setpoint must be fixed by laboratory defluoridation-capacity tests on 450/550/650 °C batches before any filter is distributed. The fluoride capacity of the output in the village's own water (0.5 to 7 mg/g across the literature) decides whether a batch serves 20 or 70 people for a month.
2. **High-voltage, high-current DC on a village site.** 155 V DC open-circuit on a cool morning, 26 A under load, DC arcs that do not self-extinguish. Mitigated by an isolator, contactor, independent over-temperature limit, earthing, two-person rule and a licensed electrician; still the hazard most likely to injure someone.
3. **Pyrolysis gas and hot vessels.** Flammable, CO- and ammonia-bearing gas from a sealed retort that must never be valved; a kiln that stays above 100 °C for two days if the cooling ports are forgotten; a retort that must not be opened hot. Mitigated by the open-vent rule, the hand-lit flare, siting 50 m from homes, CO alarm and the next-morning unloading rule. Element and thermocouple life under daily cycling is the main unknown for keeping the kiln running without the designer.

## Running the model

```bash
python3 energy_model.py                      # design case: 10 kg, 650 C, 2 h hold
python3 energy_model.py --setpoint 500       # lower setpoint
python3 energy_model.py --bone 20 --hold 3   # bigger batch, longer hold
python3 energy_model.py --mppt               # assume an MPPT heater controller
python3 energy_model.py --csv monthly.csv    # also write the monthly table
python3 diagrams/make_timeline.py            # regenerate the timeline SVG
```

No third-party packages. Every constant in the script header carries a `[Sn]` tag that resolves in `sources.md`.
