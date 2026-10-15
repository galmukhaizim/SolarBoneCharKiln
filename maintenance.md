# Maintenance: what breaks, how often, what to do

Written for a trained local operator ("the kiln keeper") and one backup. Each item is one picture in the future manual. Lifetimes marked **est.** are estimates; the real numbers come from the kiln's own logbook. Sources `[Sn]` in [sources.md](sources.md).

## Every batch (10 minutes)

| Check | How | If wrong |
|---|---|---|
| Vent pipe clear | Push the cleaning rod through the riser from the tip before loading. Tar comes out black and sticky. | Rod will not pass: do not run. Heat the pipe with the flare lighter from outside or replace the pipe section. |
| Lid gasket | Rope sits in its groove all round, no gaps, no hard crumbling pieces. | Replace the rope (spare in the box). |
| TC1 and TC2 agree cold | Both displays read the morning air temperature within 3 °C. | One reads very different, or shows "----": swap in the spare, mark the old one "bad". |
| Flare tip mesh | Look through: not blocked with tar. | Burn it clean with the lighter or swap the mesh. |
| Panels clean | Look along the glass against the sun. | Wipe with water and the soft brush (never dry-wipe dust: scratches). |
| Meter shows power | When the sun is up and the isolator is on, the panel meter shows volts and, with the heater on, amps. | Volts but no amps: fuse, contactor, E-stop or SSR. No volts: isolator or array. |
| Logbook | Write: date, bone kg, time on, time TC2 reached setpoint, time off, char kg next morning, colour, anything strange. | The logbook is what the engineer reads on each visit. |

## Every week (30 minutes)

- Clean the panels with water (Harmattan: twice a week; dust cut output by 29 % in a Walewale test when panels were not cleaned [S22]).
- Open the control box: dust out the SSR heatsink with a brush, check the box is dry, check the 12 V battery voltage (>12.4 V in the morning).
- Look at the element leads at the bushings: no discolouration, no loose nuts.
- Check the earth wire is connected at the rod and at the drum (pull gently).

## Every month (1 hour, with the backup operator)

- **Thermocouple check**: put the spare thermocouple and TC2 together in boiling water; both must read 100 °C within 3 °C. Note the readings. Compare TC1 and TC3 during a batch: they sit in the same cavity and should agree within 15 °C.
- **Element resistance**: isolator off, panels covered, measure the element with the meter. New: about 7.5 Ω cold. Rising slowly is normal (the wire thins). Over 9 Ω or open: plan a replacement.
- **Insulation resistance**: element terminal to drum must read >1 MΩ on the meter's megohm range (if the meter has one) or at least "OL" on the ohms range.
- **Limit controller test**: lower its setpoint below the cavity temperature during a batch; the contactor must drop out and the heater stop; reset it.
- **Fibre check**: through the cooling ports, look at the hot-face board for cracks or sagging; look for hot spots on the drum (hand or infrared thermometer: a spot much hotter than the rest means the fibre has slumped there).
- **Retort inspection** (cold): wall scale, bulging of the bottom, flange flatness, bolt threads.

## Parts that wear out

| Part | Life | How you know | Replacement, who, how long |
|---|---|---|---|
| **Heating coils** (Kanthal A-1, pair) | 1–3 years **est.**; no cycle-life data for this duty, **UNVERIFIED** | No amps with volts present and the SSR control LED on; element reads open circuit; or visible break through the port | Operator with the backup, isolator locked off, 2 hours. Lift out the retort, lift out the hot-face sleeve, unhook the old coil, lay the new pre-wound coil in the grooves, reconnect at the ceramic blocks. Keep one wound spare pair always. Re-order the wire when the spare is used. |
| **Thermocouples** (TC1, TC2, TC3) | 6–18 months **est.** [S31] | Reads low or drifts against the others; boiling-water check fails; reads "----" (open) | Operator, 20 minutes, unscrew the head, pull the probe, insert the spare, reconnect yellow(+)/red(−). Never extend with copper wire. |
| **Lid gasket rope** | 3–6 months | Hard, flattened, gaps, smoke leaking at the lid during a batch | Operator, 10 minutes. |
| **DC solid-state relay** | 2–5 years **est.**; shorter if the heatsink is dusty | Heater stays on after the controller says off (shorted SSR: the limit controller will trip) or never comes on (open SSR) | Operator can swap with the spare after the electrician has shown it once; isolator locked off, 30 minutes. A shorted SSR is why the limit controller and contactor exist. |
| **PID controller** | 5+ years | Blank display, erratic reading with a good thermocouple | Swap with the spare (same model, same settings written on the inside of the door). |
| **Contactor** | 5+ years | Does not pull in with 12 V on the coil; or welded closed (E-stop does not stop the heater: dangerous, isolate at once) | Electrician. |
| **Control battery** 12 V 7 Ah | 2–4 years | Morning voltage below 12.0 V, controllers reset when a cloud passes | Operator; any 12 V 7 Ah sealed battery. |
| **String fuses** | on fault only | No volts on one string | Operator, isolator off. |
| **Retort**, mild steel | 1–2 years **est., UNVERIFIED** | Heavy scale flakes, wall thinning (tap test), bottom bulging, lid no longer seals | Local welder makes a new one from the drawing; 1 week. Stainless 304: 3–6 years **est.** |
| **Vent pipe** | 1–2 years | Tar cannot be cleared, pipe corroded | Local plumber, 1 hour. |
| **Ceramic fibre** | 5+ years unless wetted or crushed | Drum hot spots, loss higher (batch takes longer in the same sun), fibre dust at the ports | Engineer visit; re-wrap the affected layer. Keep the kiln dry: the roof matters. |
| **Cooling-port plugs** | 2–3 years | Fibre filling falls out, handle loose | Local welder refills/repairs. |
| **PV modules** | 20+ years; output falls ~0.5 %/yr | Batch takes longer every year in the same sun; cracked glass; hot-spot browning | Replace the module; the array still works with one missing string. |
| **MC4 connectors, cable** | 10 years; sooner if chewed by goats or rodents | Melted connector, open string | Electrician. Keep cable in conduit. |
| **Fibre anchors, bushings** | 5 years | Loose sleeve, lead touching the drum | Engineer visit. |

## Spares kept in the locked box at the site

Two wound element coils; three thermocouples; 2 m gasket rope; one SSR; one PID controller; one contactor; four string fuses; one 12 V battery; cleaning rod; lid bolts; the multimeter; the logbook and this sheet.

## When to call the engineer

- The limit controller has tripped (find out why before resetting a second time).
- Any smell of hot plastic, any discoloured cable, any melted connector.
- The retort bulges, leaks smoke at the lid with a good gasket, or the lid will not seat.
- A batch takes more than 1 h longer than usual in the same sun (insulation, element or array problem).
- Char from a correct batch is grey or white (too much oxygen: gasket, vent back-draught, or a cracked retort) or black and tar-sticky (did not reach temperature: thermocouple reading high or a bed-centre problem).
- Treated water from the filters tests above 1.5 mg/L fluoride sooner than expected.
- Every 6 months anyway, for the inspection and to read the logbook.

## The one rule for all maintenance

**Isolator off, padlock on, panels covered, meter shows zero volts, two people present.** Then start.
