# Solar-powered bone-char kiln for fluoride removal: concept design

**Status: paper design for engineering review. Not build instructions.**
**Site: rural village near Tamale, Northern Region, Ghana (9.4 °N, 0.84 °W).**

Citation tags `[Sn]` point to entries in [sources.md](sources.md). Anything marked **UNVERIFIED** is an estimate that must be confirmed by a lab, a supplier datasheet or a field measurement before procurement.

---

## 1. Summary of the concept

A 10 kg charge of cleaned, sun-dried cattle bone is sealed in a steel retort. The retort sits in a small electrically heated chamber (Kanthal resistance coils) wrapped in 150 mm of ceramic-fibre insulation inside a 200 L steel drum. A 3.3 kWp photovoltaic array (six 550 W modules) feeds the heating coils **directly**: no inverter and no battery in the heating circuit. A PID controller with a thermocouple chops the current through a DC solid-state relay so that the chamber holds a setpoint. The retort has one open vent pipe; pyrolysis gas leaves through it and is flared at the top. The batch runs from about 07:00 to 16:00 solar time, the kiln cools overnight through two insulated cooling ports, and the char is unloaded the next morning. The filter that uses the char is a plain gravity bucket filter and needs no power at all.

Key numbers from the model (`energy_model.py`, run output in [energy_model_output.md](energy_model_output.md)):

| Item | 650 °C design case | 500 °C case (field-practice setpoint) |
|---|---|---|
| Energy into the heater per 10 kg batch | ~7.6 kWh | ~5.9 kWh |
| Steady insulation loss at hold | ~460 W | ~290 W |
| PV array that completes a batch on a mean August day (worst month) | 6 × 550 W = 3.3 kWp | 4 × 550 W = 2.2 kWp |
| Days per month that are sunny enough (real 2019–2024 daily data) | 78 % (Aug) to 100 % (Dec) | similar |
| Batches per month at 6 working days/week | 24–27 | 24–27 |
| Char per batch / per year | ~6.4 kg / ~2.0 t | same |

---

## 2. What temperature and how long: what the literature actually says

The brief asks for ~650 °C and asks for it to be verified. **The literature does not agree on a single optimum, and the disagreement is large enough to matter for both char quality and energy use.** The honest summary:

| Source | Material, atmosphere | Finding |
|---|---|---|
| CDN Nakuru / Eawag field experience, 10 t charcoal-fired kiln [S5] | mixed cattle/goat/camel bone, low oxygen | best quality at **~400 °C for 1–5 days**; ~500 °C also good but **hold at 500 °C should not exceed 2–4 h**; above that the char turns white and loses capacity |
| Dahi 2015, standard defluoridation capacity (SDC) tests on chars from the Tanzanian/Kenyan charcoal-packed furnace [S7] | firings to ~550 °C, varying air admission | black and brown char best; brown keeps 97 % of black's capacity, grey 66 %, white 44 %. Colour loss is caused **more by oxygen admission than by temperature** |
| Kaseva 2006 (Tanzania) as cited in [S2] | cattle bone | treating above **600 °C may damage the apatite structure** |
| Sawangjang et al. 2021, lab, covered crucibles (limited oxygen) [S3] | cow bone, 450/550/650 °C × 1/2/3 h | best for cow bone: **550 °C for 3 h** (0.5–0.8 mg F/g in their test) |
| Alkurdi et al. 2020, lab [S4] | sheep bone, 500–900 °C, 1–2 h, with/without N₂ | fluoride removal falls as pyrolysis temperature rises; authors suggest **650 °C** as the compromise for fluoride (900 °C for arsenic) |
| Rojas-Mayorga et al. 2013, lab tube furnace [S2] | cattle bone, N₂ atmosphere | **700 °C** optimum in their range, 7.32 mg F/g; above 700 °C hydroxyapatite dehydroxylates and capacity drops |
| Ibrahim et al. 2024, muffle furnace, Arusha bone [S9] | bovine scapula, 350–650 °C, 1–2 h | surface area and fluoride uptake **highest at 350 °C, 1 h**, falling with temperature and time |
| Mwaniki 1992 as cited in [S3], [S46] | bovine bone | black (350 °C) > grey (450 °C) > white (600 °C) |
| Medellín-Castillo et al. review [S1] | review | optimum "in the range 500–700 °C, residence time 2 h" |

Reading across these: the sources that used sealed or oxygen-starved charring (true pyrolysis) found optima from 550 °C to 700 °C. The sources that ran in muffle furnaces or charcoal-packed kilns with air present found lower optima (350–500 °C), and Dahi's work shows why: with air present, higher temperature means more oxidation to white, calcined bone. In a **sealed retort** (this design) the oxygen argument largely disappears, which is the main reason to use a retort at all.

**Design decision.** The kiln is designed to reach and hold **650 °C at the bone bed centre for 2 h** (the brief's target and the upper end of the sealed-retort optima), so that it *can* run any setpoint from 400 °C to 700 °C. The **operating setpoint is an open question for the commissioning lab programme** (section 11): produce test batches at 450, 550 and 650 °C, test their standard defluoridation capacity and the taste, colour and pH of the treated water, and then fix the setpoint. The model shows that running at 500 °C instead of 650 °C saves about 22 % of energy per batch and would allow a 4-module array, so the setpoint decision has a direct cost consequence.

**Hold time.** Lab studies used 1–3 h [S3][S9][S2]; CDN limits time at ~500 °C to 2–4 h [S5]. The model uses **2 h with the bed centre within 20 K of setpoint**; because the outer bone reaches temperature ~1 h earlier than the centre and the bed coasts for ~2 h after the heater stops, the outer bone sees about 4 h near setpoint. The thermocouple at the bed centre (TC2) is what the hold timer follows.

**Low oxygen.** The retort is sealed except for the vent. The initial air in the 20 L retort contains about 5 g of oxygen, enough to burn about 2 g of carbon: negligible. During pyrolysis the outflow of gas keeps air out. On cooling the gas contracts and draws roughly 15 L of air back in; by then the bed is below 400 °C and the effect on the char is again negligible (engineering estimate, **UNVERIFIED** by test; the commissioning programme includes weighing and colour-grading each batch).

---

## 3. How a batch works

![process flow](diagrams/process_flow.svg)

1. **Prepare bone** (no power): scrape, boil if fatty, sun-dry 1–2 weeks, break to 20–50 mm pieces, store dry. Drying is free and removes most of the water that would otherwise cost about 0.8 kWh per batch to boil off.
2. **Load**: 10 kg bone into the retort, fit the lid with its ceramic-rope gasket, bolt it, fit TC2 thermowell, drop the retort into the chamber, close the kiln lid, connect the vent riser.
3. **Heat**: switch on at ~07:00. The PV array drives the coils through the SSR as soon as there is about 150 W/m² of sun. The PID holds the cavity at setpoint + 60 K (710 °C for a 650 °C bone target). On a mean August day the bed centre reaches 630 °C at about 13:40.
4. **Flare**: from about 250 °C bone temperature (roughly 10:00) visible white smoke appears at the vent tip. The operator lights it with a long lighter. The flame burns until the organics are gone (about 2 h), then dies by itself.
5. **Hold**: 2 h after TC2 reaches 630 °C the timer relay (or the operator, by the clock) drops the contactor. On a mean August day that is about 15:40.
6. **Cool**: 2 h after heater-off, the operator pulls the top and bottom cooling-port plugs with a hook. Natural draught through the heater gap cools the retort. The model gives the retort below 100 °C about 12 h after heater-off (around 04:00). **With the ports closed the kiln would still be above 100 °C two days later**: the ports are not optional.
7. **Unload** next morning when TC2 and the retort read below 60 °C. Sort by colour, keep black and brown, set soft or black-and-sticky pieces aside for re-charring. Crush, sieve to 0.5–2 mm, wash until the water runs clear, sun-dry, bag.

![batch timeline](diagrams/batch_timeline.svg)

---

## 4. Kiln: sealed retort inside an insulated chamber

![kiln cross-section](diagrams/kiln_cross_section.svg)

### 4.1 Retort (the sealed vessel)

- Cylinder, 250 mm inside diameter × 450 mm tall, 3 mm plate, flat bottom, flanged top with a bolted lid and a ceramic-rope gasket (1200 °C grade). Bed volume 20 L holds 10 kg of 20–50 mm bone at an assumed bulk density of 500 kg/m³ (**UNVERIFIED**; CDN's finished char granules are ~700 kg/m³ [S15], so broken raw bone will be lighter).
- Material: **304 stainless** if the budget allows (welded locally from plate, or from stainless pipe), otherwise mild steel. Mild steel oxidises on its outside face at 700 °C and will scale and thin; expect 1–2 years, treat as a wear part. Stainless should last several years. No published lifetime data for this duty: **UNVERIFIED**.
- Why not a scrap LPG cylinder: Ghana's Fire Service classifies old cylinders as hazardous and cutting one is an explosion risk [S43]. Fabricating from plate is safer and gives the right size.
- A 6 mm steel thermowell through the lid carries TC2 to the bed centre. Two lifting lugs on the flange take a hook or a simple hoist.
- Aspect ratio: a 250 mm diameter was chosen so that the bed centre reaches temperature within ~1 h of the wall. Packed bone conducts badly (assumed 0.3 W/m·K, **UNVERIFIED**) and in the model a 350 mm diameter retort for a 40 kg batch lags by several hours. Scale by adding retorts, not by widening one.

### 4.2 Heater chamber

- 30 mm annular gap around the retort. Two Kanthal A-1 spiral coils on ceramic tubes or in grooves of a ceramic-fibre board sleeve, upper and lower halves, wired in series. Leads exit through ceramic bushings in the drum wall to a terminal box.
- The retort takes heat mainly by radiation from the coils (modelled with an effective emissivity of 0.7 [S19]).

### 4.3 Insulation

- Inner 50 mm ceramic-fibre blanket at 128 kg/m³ (conductivity 0.13 W/m·K at 600 °C [S17]), outer 100 mm at 64 kg/m³ (0.19 W/m·K at 600 °C). Both are rated for 1260 °C classification, 1180 °C continuous use [S17], far above the 710 °C hot face.
- Why fibre, not firebrick: the whole insulation weighs 13 kg and stores ~1.5 kWh; insulating firebrick (JM23, 480 kg/m³ [S30]) of the same thickness would weigh over 50 kg and store several times more heat, which is lost every single day. Dense local clay bricks are worse still. Fibre is imported either way (not found from Ghanaian stock, **UNVERIFIED**), but a single roll serves one kiln with spare.
- Outer shell: a 200 L steel drum (572 mm inside, 851 mm tall) protects the fibre. The model's 150 mm build-up needs 610 mm, so with a drum the outer layer is 90 mm instead of 100 mm (about +8 % loss) or the drum is cut and extended. The lid of the drum becomes the removable kiln lid with its own 150 mm of fibre.
- Model results at 710 °C hot face: **460 W** steady loss, outer skin about 50 °C in 31 °C ambient: hot to the touch but not a burn hazard with brief contact. Guards still required (safety.md).

### 4.4 Cooling ports

Two 150 mm openings with insulated plugs, one in the lid and one low in the side. Opened after heater-off, they create a chimney draught through the heater gap. Modelled with an effective 8 W/m²·K on the retort shell plus radiation out of the top port (**UNVERIFIED**; the first prototype should log the cooling curve).

### 4.5 Vent and flare

- One 25 mm steel pipe from the retort lid, through the kiln lid, rising about 1.5 m. **Never a valve, never a cap while hot.** A blocked vent turns the retort into a pressure vessel.
- Flare tip: a short cap with side holes and a stainless mesh flame arrestor. The operator lights the gas by hand when visible smoke appears. An alternative for later versions is to lead the vent back into the heater chamber so the gas burns there and contributes heat; CDN's furnace and the 1997 charcoal-packed furnace both burn the "evil-smelling gases" [S5][S8]. Not in version 1 because it couples the gas path to the electrical chamber and complicates fault behaviour.
- Tar condenses in cool parts of the pipe. The riser is straight so a rod can be pushed through it, and it is cleaned every batch (maintenance.md).

---

## 5. Electrical: how the panels drive the coils

![electrical schematic](diagrams/electrical_schematic.svg)

### 5.1 Three options compared

| Option | What it is | Pros | Cons | Verdict |
|---|---|---|---|---|
| **A. PV-direct + SSR chopper** (chosen) | Array wired straight to the coil through a DC solid-state relay; PID controller chops the current to hold temperature | Fewest parts; no battery; no power electronics to fail; coils accept any voltage; losses only in cable and SSR | Array runs off its maximum-power point when the fixed resistance does not match the I-V curve; element resistance must be chosen for the site | **Chosen.** With the element resistance set at 1.6 × the STC value, the model's direct-coupling efficiency is 90–94 % of MPP energy on mean days every month. |
| B. MPPT DC-DC heater controller | Dedicated PV-to-resistive-load controller (e.g. the SolBox class, up to ~3.5 kW, 70 V input [S24]) | Tracks MPP, so +2–5 % energy on hazy days, more if the element is badly matched | Imported electronic box, ~US$150–400, single point of failure, voltage limits (many are 70–150 V) constrain the string design; battery-charging MPPT controllers do **not** work on a resistive load [S50] | Not justified for +3 % (model: 7.6 kWh vs 7.6 kWh, because demand, not supply, caps the batch). Keep as a documented upgrade. |
| C. Inverter (AC) | Off-grid inverter + battery bank, or a grid-tied setup | Standard AC parts | Needs a battery bank (the cost driver the brief wants to avoid); inverter + battery efficiency ~80 %; nothing about a resistive coil needs AC | Rejected. |
| D. Grid | Ghana's grid tariff for non-residential users is GHS 1.78–2.16 per kWh [S35], i.e. GHS 14–16 (US$1.2–1.4) per batch | Cheapest per batch where the grid exists and works | Rural grid reliability; the 11 % of Ghanaians without electricity are mostly in the northern rural areas [S36] | Worth a hybrid later: a changeover switch and a rectifier would let the kiln run on grid power on cloudy days. Not in version 1. |

### 5.2 Array and element design (from the model)

- **Design array: 6 modules, 3 in series × 2 strings** (3s2p): 3.3 kWp, 126 V / 26 A at STC, cold-morning open-circuit voltage 155 V. The alternative 2s3p (84 V / 39 A, Voc 104 V) gives identical batch performance; it is safer by voltage but needs a 60 A SSR and 10 mm² cable. The choice should follow which DC relay is easier to buy and keep as spare.
- **Element: 7.7 Ω hot, two coils of 2.5 mm Kanthal A-1, 25.5 m total, 0.89 kg**, surface load 1.45 W/cm² at the worst-case 2.9 kW (Kanthal allows 3–4 W/cm² on spirals at 1000 °C furnace temperature [S27]; our chamber is cooler, so this is conservative, which buys element life).
- Why 7.7 Ω and not the 4.8 Ω that matches the STC maximum-power point: the days that size the system are hazy, hot August days with peak irradiance near 570 W/m², and on those days the maximum-power point of the hot array sits at a higher resistance. The model sweeps the resistance and picks the smallest value within 3 % of the best August energy. At full sun the 7.7 Ω coil draws about 2.1 kW instead of the 2.9 kW available, which does not matter because the controller would throttle it anyway.
- Peak coil power 1.4–2.9 kW; batch energy 7.6 kWh at 650 °C.

### 5.3 Control and protection

- **PID controller** (type K input, SSR drive, 12–24 V DC supply, range to at least 1000 °C) on **TC1** in the cavity. Setpoint = bone setpoint + 60 K. Proportional band ~20 K; the PID drives the SSR with a 1–2 s period.
- **Independent over-temperature limit** on **TC3** (second controller or limit thermostat, trips at 850 °C, manual reset) drops the **DC contactor**. The contactor is the only device that interrupts the heater under load other than the isolator; the emergency-stop button and the hold timer are in series with its coil.
- **TC2** at the bed centre drives the display and the 2 h hold timer. It is the quality-control thermocouple.
- **DC isolator** (2-pole, ≥250 V DC, 32 A) and **string fuses** (gPV, 20 A) at the array. All frames, drum, retort and boxes bonded to an earth rod.
- **Control power**: a 20 W panel, a small charge controller and a **12 V 7 Ah battery** run the controllers, display, timer and contactor coil (about 5 W). This is the one battery in the design, costs about US$30–40, and exists so that the controllers never brown out while the main array is weak. A no-battery alternative is a 150 V-to-12 V DC-DC converter fed from the main array (cheap, but it would reset the controller every cloud). The brief's "smallest possible battery" is met.
- **Why not simply a thermostat**: an on/off thermostat with a mechanical contactor would cycle the DC contactor thousands of times a year; DC arcing wears contacts fast. The SSR does the cycling, the contactor only switches a few times per batch.

### 5.4 Why direct coupling works here

A PV module behaves like a current source up to its knee and a voltage source after it. A fixed resistor sits where its load line crosses the curve. The model solves this with a single-diode I-V model fitted to the module datasheet [S25], with cell temperature from the NOCT relation and derates for soiling and wiring, at every minute of a half-sine irradiance day. For the chosen 7.7 Ω coil:

| Irradiance, 30 °C ambient | Coil power | Share of array MPP |
|---|---|---|
| 1000 W/m² | 2.1 kW | 72 % |
| 500 W/m² | 1.43 kW | 98 % |

The "lost" 28 % at full sun is energy the kiln could not have used anyway once at temperature.

---

## 6. Temperature control sensors

- Type K thermocouples, 6 mm sheath (Inconel 600 preferred, 310 stainless acceptable), 300 mm, with mineral insulation. Type K in Inconel is usable to 1200 °C and drifts measurably after ~1000 h near that temperature [S31]; at our 700–850 °C the drift is slower but still real, so TC1 and TC2 are cross-checked against each other at every batch and replaced on a schedule (maintenance.md). A spare of each is kept in the control box.
- Compensating cable (type K extension wire), not copper, between the thermocouple and the controller.

---

## 7. Solar resource and why August sizes the system

| Dataset | Jan | Feb | Mar | Apr | May | Jun | Jul | Aug | Sep | Oct | Nov | Dec |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| NASA POWER 2001–2025, horizontal, kWh/m²/day [S20] | 5.20 | 5.42 | 5.70 | 5.86 | 5.74 | 5.17 | 4.66 | **4.46** | 4.74 | 5.51 | 5.53 | 5.21 |
| PVGIS SARAH3 2015–2020, horizontal [S21] | 6.27 | 6.72 | 6.54 | 6.56 | 6.16 | 5.56 | 4.93 | 4.97 | 5.15 | 5.94 | 6.19 | 6.04 |
| NASA clearness index [S20] | 0.58 | 0.56 | 0.56 | 0.56 | 0.55 | 0.51 | 0.46 | 0.43 | 0.46 | 0.56 | 0.61 | 0.60 |

Two findings that change the usual assumptions:

1. **The Harmattan (Dec–Feb) is not the low-sun season for Tamale.** The clearness index is highest in Nov–Jan. The dust haze cuts clear-sky irradiance by only a few percent in the satellite record. What the Harmattan does is **soil the panels**: a measured 28.7 % power loss over Nov–Feb at Walewale without cleaning [S22]. The model therefore applies a soiling derate of 0.85 in Dec–Feb and 0.90 in Nov assuming **weekly cleaning** (**UNVERIFIED** residual; a dirty array in January will underperform the model).
2. **The rainy season (Jul–Sep) is the real constraint.** Irradiation falls to 4.5 kWh/m²/day and, more importantly, the day-to-day spread widens: in 2019–2024 only 78 % of August days exceeded the 3.6 kWh/m² the batch needs, against 99–100 % in Nov–Jan.

The two datasets disagree by 15–20 %. The model uses the more conservative NASA POWER series for sizing and shows PVGIS for comparison. A pyranometer or even the PV array's own logged output during year 1 would settle which is closer for the actual site.

---

## 8. Energy model results (10 kg, 650 °C, 2 h hold, 3.3 kWp)

| Month | Bed centre reaches 630 °C | Heater kWh | Days sunny enough | Batches/month (max 6/week) |
|---|---|---|---|---|
| Jan | 13:24 | 7.6 | 99 % | 27 |
| Apr | 12:42 | 7.6 | 95 % | 26 |
| Aug | 13:42 | 7.6 | 78 % | 24 |
| Nov | 13:06 | 7.6 | 99 % | 26 |

Full table, the static energy budget, the temperature trace and the scaling table are in [energy_model_output.md](energy_model_output.md).

Energy budget per batch (closed form, 650 °C): bone water 0.8 kWh, bone organics 0.6, bone mineral 0.9, retort steel 1.4, heater cavity 0.4, insulation stored 1.5, conduction loss 1.5: **7.0 kWh** (the transient simulation gives 7.6 kWh because the real hold is longer than 2 h). Only 33 % of the energy goes into the bone; the rest heats steel and fibre or leaks. That is why the scaling section matters.

---

## 9. How the design scales

From the model's scaling table (same insulation build-up, smallest array passing a mean August day, 650 °C):

| Bone per batch | Retort (mm) | kWh per batch | kWh per kg char | Array |
|---|---|---|---|---|
| 5 kg | 198 × 357 | 4.7 | 1.49 | 4 modules, 2.2 kWp |
| **10 kg** | **250 × 449** | **7.6** | **1.19** | **6 modules, 3.3 kWp** |
| 20 kg | 315 × 566 | 12.2 | 0.96 | 8 modules, 4.4 kWp |
| 40 kg | 350 × 915 | 21.4 | 0.84 | 15 modules, 8.2 kWp |

Rules for scaling:

- Energy per kg of char falls as batches grow because stored heat and insulation loss grow slower than the load. Going from 10 to 20 kg costs 33 % more panels for 100 % more char.
- Do not widen the retort beyond ~300 mm; the bed centre lags by hours. Scale with **two retorts in one chamber** or a second kiln.
- Two kilns on one array is a bad idea; two kilns with two arrays is simply two of the same design, easier to keep spares for.
- The alternative scaling lever is the setpoint: at 500 °C the 10 kg kiln runs on 4 modules.

---

## 10. Design choices and the reasoning behind each

| Choice | Alternatives considered | Why this one |
|---|---|---|
| Electric resistance heating from PV | charcoal-fired kiln as CDN uses; solar thermal concentrator | Electric gives a controlled, repeatable temperature and a sealed, oxygen-free retort, which the literature says is the key to quality [S7]. Charcoal kilns need 10–14 days per batch [S5] and emit CO and SO₂ [S41]. A concentrator cannot hold 650 °C for hours without tracking and a receiver, both high-maintenance. |
| Sealed retort rather than heating the bone in the chamber | open chamber with air control | A retort separates the oxygen question from the heating question; the coils sit in air (Kanthal needs air to form its protective oxide) while the bone sits in its own pyrolysis gas. |
| Kanthal A-1 | nichrome 80/20; silicon carbide rods | A-1 is rated to 1400 °C in air, lasts 2–4 times as long as nichrome at the same temperature [S26], is sold by the metre, and can be coiled by hand on a mandrel. SiC rods need special terminals and are brittle. |
| Ceramic fibre | insulating firebrick; local clay brick + sand (CDN's wall) | Lowest stored heat and mass; a daily cycle punishes thermal mass. See 4.3. |
| Direct PV coupling | MPPT; inverter | Fewest parts, no battery; the loss is small because demand, not supply, caps the batch (5.1). |
| PID + SSR on the cavity, timer on the bed centre | one thermocouple in the bed | Controlling on the bed thermocouple would let the coils overshoot by hundreds of degrees while the bed lags (the model shows a 1 h lag). Controlling on the cavity protects the coils; the bed sensor times the hold. |
| Two cooling ports | leaving the kiln sealed; lifting the hot retort out | Sealed, the kiln is still >100 °C after two days (model). Lifting a 600 °C retort is the most dangerous step imaginable. Ports let the kiln cool in place overnight. |
| Hand-lit flare | afterburner in the heater chamber; condensation trap | Simplest thing that destroys the smell, the tar and the CO. Upgrade path documented. |
| 200 L drum shell | welded sheet box | Drums are everywhere in Ghana; a cylinder also has the least surface area for its volume. |
| 10 kg batches | 5 kg; 20 kg | Enough char per batch to fill most of one household filter (CDN uses 8.4 kg per 20 L bucket [S6]); small enough for one person to lift the retort cold (~25 kg loaded). |

---

## 11. Open questions for the engineer and the lab

Items that must be answered before anything is built for households:

1. **Setpoint and hold.** Make test batches at 450, 550 and 650 °C (2 h hold each) and have a laboratory run the standard defluoridation capacity test (Dahi's SDC procedure [S7], 100 mL of 5 mg F/L per gram) plus colour, pH, turbidity and taste of first-flush treated water. Candidate labs: CSIR Water Research Institute, which already works on fluoride in Northern Ghana with Eawag [S44]; the engineering faculties at KNUST or the University for Development Studies in Tamale. Whether CSIR-WRI's Tamale office has a fluoride-capable lab is **UNVERIFIED**.
2. **Fluoride capacity of the output in the real water.** Lab values span 0.5 mg/g [S3] to 7 mg/g [S2]; CDN's design value is ~2 mg/g [S6]. The batches-to-households arithmetic in the model (1000 L per kg char at 3 mg/L raw water) scales directly with this number. A column test with the village's own borehole water is required.
3. **Bone bulk density and bed conductivity**, which set retort size and the centre lag. Weigh a 20 L bucket of broken bone; log TC2 against TC1 on the first batches.
4. **Char yield and mass balance**: weigh bone in and char out; the model assumes 64 % (cf. 62 % charred whole bone in [S8]).
5. **Element life** under daily cycling to ~850 °C wire temperature. Kanthal publishes no cycle-life figure for this duty; **UNVERIFIED**. Plan on a spare pair of coils from day one.
6. **Thermocouple drift**: cross-check TC1/TC2/TC3 monthly against each other and against a boiling-water point.
7. **Cooling-port effectiveness**: the modelled 12 h to 100 °C rests on an assumed draught coefficient. Log the first ten cooling curves.
8. **Soiling in the Harmattan with weekly cleaning**: log array output in Dec–Feb.
9. **Retort material life** (mild steel vs 304) at 700 °C daily cycles.
10. **Pyrolysis gas and flare**: confirm the flare lights reliably and stays lit; measure CO at the operator's position with a cheap CO alarm during the first batches.
11. **Regulatory**: whether Ghana's EPA requires any permit for a pyrolysis unit of this size, and whether the Ghana Standards Authority drinking-water standard (GS 175, fluoride limit assumed 1.5 mg/L as WHO [S29]; **UNVERIFIED**) requires certification of the filter product.
12. **Ownership and money**: who owns the kiln, who buys the bone, who pays for elements and thermocouples. CDN sells bone char at about US$42 per 60 L sack [S5]; a cost model for this village is needed.

---

## 12. What this design is not

- It is not a filter design. The bucket filter (CDN pattern: ~8.4 kg char in a 20 L bucket with a tap, gravity flow [S6]) is the proven no-power part and is referenced, not redesigned.
- It is not a build manual. Section drawings, weld details, a control panel wiring diagram with part numbers and a test procedure are the next step after review.
