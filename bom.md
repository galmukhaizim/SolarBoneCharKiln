# Bill of materials (indicative prices, October 2026)

Prices are rough planning figures, not quotes. Exchange rate used: **GHS 11.8 per US$** (Bank of Ghana interbank, 13 Oct 2026 [S34]). Sources: `[Sn]` in [sources.md](sources.md). **"Est."** = engineering estimate from marketplace listings or comparable parts, to be replaced by supplier quotes. **UNVERIFIED** = no price source found.

Columns: **GH** = normally available in Ghana (Accra/Kumasi/Tamale markets or importers' stock); **IMP** = must be imported (Alibaba/Indian suppliers/EU); **wear** = consumable, see maintenance.md.

## A. PV array and DC wiring

| # | Item | Qty | Unit US$ | Line US$ | Source | Notes |
|---|---|---|---|---|---|---|
| A1 | 550 W mono PERC module, 144 half-cell, 41.9 V Vmp | 6 | 115–160 | 690–960 | GH | Jiji listings GHS 1,360 (570 W) to GHS 1,900 (560–620 W) in Accra [S33]; vendor guides quote up to GHS 6–10/W, so get three quotes. Alternative 4 modules if the lab fixes 500 °C. |
| A2 | Mounting frame, galvanised pipe/angle, ground mount, 10–15° tilt, 1.5 m clearance, concrete feet | 1 | 150–300 | 150–300 | GH | Local welder. |
| A3 | PV cable 6 mm², double-insulated, UV rated | 40 m | 1.5–2.5/m | 60–100 | GH | Importers in Accra stock it. |
| A4 | MC4 connectors, pairs | 8 | 2–4 | 16–32 | GH |  |
| A5 | String fuse holders + gPV fuses 20 A, 1000 V DC | 2 + 4 | 8 | 30–50 | GH/IMP | Keep 2 spare fuses. |
| A6 | DC isolator, 2-pole, ≥250 V DC, 32 A, enclosure | 1 | 30–60 | 30–60 | GH/IMP | Solar isolators are stocked by PV installers. |
| A7 | Earth rod 1.5 m, clamp, 10 mm² earth wire, bonding lugs | 1 set | 30–50 | 30–50 | GH |  |
| A8 | Lightning/surge arrester, DC type 2 | 1 | 30–60 | 30–60 | IMP | Optional but recommended on an exposed site. |
| | **Subtotal A** | | | **1,040–1,610** | | |

## B. Kiln body

| # | Item | Qty | Unit US$ | Line US$ | Source | Notes |
|---|---|---|---|---|---|---|
| B1 | Retort: 3 mm 304 stainless plate/pipe, 250 ID × 450 mm, flange, lid, gasket groove, lugs, welded | 1 | 200–350 | 200–350 | GH (fabricated) | Mild steel version US$80–150 (**wear**, 1–2 yr, UNVERIFIED). |
| B2 | Ceramic-rope gasket 10 mm, 1200 °C grade | 2 m | 5/m | 10–20 | IMP | **wear**, replace when it no longer seals. |
| B3 | Lid bolts M10 stainless, 8 off, + spares | 16 | 0.5 | 8 | GH |  |
| B4 | 200 L steel drum, clean, with lid and ring | 1 | 20–40 | 20–40 | GH | Must never have held fuel or chemicals; steam-clean. |
| B5 | Ceramic-fibre blanket 128 kg/m³, 25 mm × 610 mm × 7.3 m roll (standard roll) | 1 roll | 90–180 | 90–180 | IMP | Est. from Alibaba listings; one roll covers the inner 50 mm (two wraps) with spare. **UNVERIFIED** price. |
| B6 | Ceramic-fibre blanket 64 kg/m³, 50 mm × 610 mm × 3.6 m roll | 1 roll | 60–120 | 60–120 | IMP | Outer 100 mm (two wraps). |
| B7 | Ceramic-fibre board 25 mm, 1260 °C, for hot-face sleeve and element grooves, 1 m² | 1 | 40–80 | 40–80 | IMP |  |
| B8 | Ceramic element support tubes 10 mm × 450 mm, or ceramic insulator beads | 4 + spares | 5 | 20–40 | IMP |  |
| B9 | Ceramic bushings for element leads through the drum | 4 | 3 | 12 | IMP |  |
| B10 | Vent pipe 25 mm NB steel, 2 m, flare tip with mesh flame arrestor | 1 | 15–30 | 15–30 | GH |  |
| B11 | Cooling-port plugs (2), fibre-filled steel cans with handles, and port liners | 2 | 15 | 30 | GH (fabricated) |  |
| B12 | Stand, angle iron, 4 legs, 300 mm clearance; lifting hook/pole for plugs | 1 | 40–80 | 40–80 | GH |  |
| B13 | Stainless hardware cloth 1 mm (flare arrestor), anchors for fibre (stainless pins/washers) | lot | 20 | 20 | IMP |  |
| | **Subtotal B** | | | **565–1,010** | | |

## C. Heating element and sensors

| # | Item | Qty | Unit US$ | Line US$ | Source | Notes |
|---|---|---|---|---|---|---|
| C1 | Kanthal A-1 wire 2.5 mm (or FeCrAl equivalent), 0.9 kg for one element pair | 1 + 1 spare = 2 kg | 20–45/kg | 40–90 | IMP | Indian listings ₹1,500–2,000/kg for Kanthal A1 [S49]; genuine Kanthal from Europe costs more. **wear**. Coil on a 20 mm mandrel. |
| C2 | Type K thermocouple, 6 mm Inconel 600 sheath, 300 mm, with terminal head | 3 + 3 spare | 10–30 | 60–180 | IMP | **wear**. Cheap stainless-sheath units (US$5–10) are acceptable for TC3 only. |
| C3 | Type K compensating cable, 10 m | 1 | 15 | 15 | IMP |  |
| C4 | Steel thermowell 6/10 mm × 400 mm for TC2 | 1 + 1 | 10 | 20 | GH (fabricated) |  |
| C5 | Element terminal blocks, ceramic, 60 A | 4 | 3 | 12 | IMP |  |
| | **Subtotal C** | | | **147–317** | | |

## D. Control and switching

| # | Item | Qty | Unit US$ | Line US$ | Source | Notes |
|---|---|---|---|---|---|---|
| D1 | PID controller, type K, SSR output, 12–24 V DC supply, range ≥1000 °C (e.g. Inkbird ITC-106VL class or REX-C100 24 V variant) | 1 + 1 spare | 25–45 | 50–90 | IMP | REX-C100 kits with 40 A SSR list at US$36–55 [S37] but those SSRs are AC-only; do not use them for the DC heater. |
| D2 | Limit controller / digital thermostat with relay, type K, 12 V | 1 | 20–40 | 20–40 | IMP | Trips at 850 °C, manual reset. |
| D3 | DC solid-state relay, MOSFET, ≥200 V DC, ≥60 A, 3–32 V control (Celduc SCM class [S32]) | 1 + 1 spare | 40–200 | 80–400 | IMP | Industrial part ~£167 (Teledyne S20DC100, but only 130 V operating, so not for 3s strings) [S32]; Chinese "SSR-xxDD" clones US$15–30, less reliable; buy one industrial + one clone spare. **wear** (heat). |
| D4 | Heatsink for SSR, 0.5 K/W, with thermal paste; box with louvres | 1 | 15–30 | 15–30 | IMP/GH |  |
| D5 | DC contactor, 200 V DC / 40 A, 12 V coil (EV-type) | 1 + 1 spare | 25–60 | 50–120 | IMP |  |
| D6 | Emergency-stop mushroom button, latching | 1 | 8–15 | 8–15 | GH/IMP |  |
| D7 | Hold timer relay, 12 V, 0–10 h | 1 | 8–15 | 8–15 | IMP | Optional; operator can use a clock. |
| D8 | Panel meter: DC volt/amp/watt meter, 200 V / 50 A shunt | 1 | 15–25 | 15–25 | IMP | Shows the operator that the array is delivering. |
| D9 | Control power: 20 W PV module, 12 V 5 A PWM charge controller, 12 V 7 Ah sealed battery | 1 set | 40–70 | 40–70 | GH | The only battery in the system. **wear** (battery 2–4 yr). |
| D10 | Enclosure IP54, DIN rail, terminals, 12 V fuses, glands, labels | 1 | 40–80 | 40–80 | GH |  |
| | **Subtotal D** | | | **326–885** | | |

## E. Tools, PPE and site

| # | Item | Qty | Unit US$ | Line US$ | Source | Notes |
|---|---|---|---|---|---|---|
| E1 | Dry-powder fire extinguisher 6 kg + sand bucket + shovel | 1 | 40–60 | 40–60 | GH |  |
| E2 | Leather gauntlets, face shield, goggles, FFP2 dust masks, apron | 2 sets | 30 | 60 | GH |  |
| E3 | CO alarm (battery) | 1 | 20–30 | 20–30 | IMP |  |
| E4 | Clamp meter with DC amps, multimeter, infrared thermometer | 1 set | 60–120 | 60–120 | GH/IMP |  |
| E5 | Long gas lighter / torch for the flare | 2 | 5 | 10 | GH |  |
| E6 | Crusher (hand mill or hammer + steel plate), sieves 0.5 / 2 / 4 mm, washing tubs, drying racks | 1 set | 80–200 | 80–200 | GH |  |
| E7 | Fenced, roofed charring site ≥50 m from houses, gravel floor, water point | 1 | 200–600 | 200–600 | GH | Local materials and labour. |
| E8 | Fabrication and installation labour (welder, electrician, 5–8 days) | lot | 200–400 | 200–400 | GH |  |
| E9 | Freight and duty on imported items (fibre, element, SSR, controllers) | lot | 150–400 | 150–400 | | Depends on consolidation. |
| | **Subtotal E** | | | **820–2,070** | | |

## Totals

| | Low | High |
|---|---|---|
| A PV and DC wiring | 1,040 | 1,610 |
| B Kiln body | 565 | 1,010 |
| C Element and sensors | 147 | 317 |
| D Control and switching | 326 | 885 |
| E Tools, PPE, site, labour, freight | 820 | 2,070 |
| **Total, US$** | **~2,900** | **~5,900** |
| **Total, GHS (at 11.8)** | **~34,000** | **~70,000** |

Excluded: the household filters themselves, laboratory testing (budget US$300–800 for the commissioning programme, **UNVERIFIED**), a fluoride field photometer (US$500–1,000 if the project wants its own testing), transport to site.

## Wear parts and recurring cost (10 kg kiln, ~300 batches/year)

| Part | Expected life | Basis | Annual cost US$ |
|---|---|---|---|
| Kanthal coils (pair) | 1–3 yr (**UNVERIFIED**; daily cycling to ~850 °C wire temperature, below Kanthal's 1400 °C rating) | Kanthal life is 2–4× nichrome at the same temperature [S26]; no cycle data for this duty | 20–50 |
| Thermocouples (3) | 6–18 months | drift and sheath attack at high temperature [S31] | 30–90 |
| DC SSR | 2–5 yr if the heatsink is kept clean | manufacturer ratings; clones shorter | 15–80 |
| Retort (mild steel) | 1–2 yr | scaling at 700 °C, **UNVERIFIED** | 50–100 |
| Retort (304 stainless) | 3–6 yr, **UNVERIFIED** | | 40–80 |
| Lid gasket | 3–6 months | compression set | 20 |
| Control battery 12 V 7 Ah | 2–4 yr | | 10 |
| Ceramic fibre | 5+ yr unless wetted or crushed | | 20 |
| Bone | 300 batches × 10 kg | CDN pays ~US$0.07/kg [S5]; Ghana price **UNVERIFIED** | 200–400 |
| **Total recurring** | | | **~400–850 /yr** for ~2 t of char |

Comparison: the same ~2,300 kWh/year from the grid at the non-residential tariff [S35] would cost about US$350–420 if the grid were available and reliable, which in these villages it often is not [S36].
