# Safety review

This kiln combines four hazards that a village workshop does not normally meet at once: a 700 °C furnace, a lethal DC voltage, a flammable and toxic gas stream, and a sealed vessel that is heated. None of them is exotic, but each needs a rule that survives without the designer present. The rules below are written to become a one-page picture sheet later. Sources `[Sn]` are in [sources.md](sources.md).

## 1. Siting: charring is done away from homes

- The charring site must be **at least 50 m from the nearest house, kitchen or animal pen, downwind of the village in the prevailing (Harmattan, north-east) wind, fenced, with a roof over the kiln and control box but open sides**. The 50 m figure is an engineering choice, not a regulation; Ghana EPA requirements for a unit of this size are **UNVERIFIED** and must be asked.
- Pyrolysis gas from bone contains carbon monoxide, carbon dioxide, methane and other light hydrocarbons, ammonia and nitriles [S40]; a charcoal-fired bone-char workshop in Tanzania emitted 135 g of CO and 3.9 g of SO₂ per kg of char [S41]. The flare destroys most of it, but a flare that goes out in the wind vents it raw. This is why the site is remote and open-sided.
- Children never enter the fence. Bone storage attracts dogs and flies; keep it under a roof and off the ground [S5].

## 2. Burns and fire

| Risk | Where | Rule |
|---|---|---|
| Kiln skin ~50 °C in the shade, hotter in sun; lid area and vent pipe hotter | drum, lid, vent riser | A wire-mesh guard 150 mm off the drum and lid; the vent riser is sleeved in fibre to 1.2 m above the lid. |
| Cooling-port plugs: inner face ~700 °C when pulled | plugs | Pulled only with the 1 m hook, placed on the steel plug stand, never on the ground or near anything that burns. Pulling the plugs is the **only** reason to be within 1 m of the kiln while it is hot. |
| Opening a hot retort | retort | Never opened above 60 °C on TC2 and the retort surface. Hot char in air can ignite (it is activated carbon with residual tar) and a hot sealed vessel can hold CO [S39]. |
| Flare flame 0.3–0.5 m at the vent tip | vent | Nothing combustible within 2 m of the tip; the roof above the tip is sheet metal with a 0.5 m clearance; the operator lights it from arm's length with a long lighter, face shield on. |
| Bone grease on the floor | site | Gravel or concrete floor, not straw. |
| Grass fire from the flare in the dry season | site | 3 m cleared strip inside the fence; sand bucket and 6 kg dry-powder extinguisher at the gate. |

## 3. Electrical: high-current, high-voltage DC

- The array open-circuit voltage is **155 V DC on a cool morning** (3s2p) and it is live whenever light falls on the panels. Above about 60 V DC is treated as hazardous-live in IEC and UL practice, and DC arcs do not self-extinguish the way AC arcs do at the zero crossing. A pulled MC4 connector or element terminal under load will draw an arc that can sustain itself.
- Rules:
  1. Only the **DC isolator** and the **contactor** break the heater circuit under load. The SSR is not an isolator.
  2. Before any work in the element terminal box or control box: isolator OFF, isolator padlocked, panels covered with the tarpaulin, voltage checked at the terminals with the meter. Two-person rule.
  3. All exposed metal bonded to the earth rod: module frames, mounting frame, drum, retort, control box, element box.
  4. String fuses (gPV) in each string, a DC surge arrester, and the whole DC run in conduit or armoured cable. No joints outside enclosures.
  5. The 2s3p alternative (104 V, 39 A) halves the voltage but almost doubles the current; cables and the SSR must be rated accordingly. Either way the circuit is dangerous.
- Element failure modes: a broken Kanthal wire can arc to the drum through the fibre if a lead touches the shell. Leads pass through ceramic bushings; the drum is earthed; a fault to earth blows the string fuse or, if the array current is below the fuse rating (it often will be), simply flows: so **earth continuity is checked monthly**.
- Lightning: an exposed array on a plain near Tamale is a target during the rainy season. Surge arrester and earth rod are not optional.
- Fire in the control box: the SSR runs warm (at 26 A it dissipates roughly 30–40 W). It sits on a heatsink in a louvred metal box, never in a plastic box, with a 10 cm clear space.
- Who may work on it: a licensed electrician for installation and any wiring change; the trained operator may only operate the isolator, E-stop and controllers, and replace a fuse with the isolator off.

## 4. Pyrolysis gas: toxic and flammable

- The retort is sealed except for one 25 mm vent that is **never valved, capped or reduced**. A blocked vent turns the retort into a pressure vessel; the ~2.6 kg of volatiles from 10 kg of bone leave over roughly two hours, which is tens of litres of hot gas per minute at the peak (estimate, **UNVERIFIED**), and a 3 mm steel cylinder with a bolted lid is not a pressure vessel. The vent riser is straight so a rod can be pushed through it every batch to remove tar.
- The gas is lit when visible smoke appears (bone bed ~250 °C). Until it is lit, and if the flame blows out, the gas vents raw at 1.5 m above the lid; the open-sided roof and the 50 m exclusion handle this. A mesh flame arrestor in the tip stops the flame travelling back into the pipe.
- **Explosion risk on cooling**: a retort or chamber that has cooled while sealed can contain a CO/air mixture; the gasworks literature attributes many retort explosions to exactly this [S39]. The vent stays open throughout cooling and the retort is opened only below 60 °C.
- A battery CO alarm hangs at the operator's position under the roof. If it sounds, the operator steps upwind and waits; nothing on the kiln needs an immediate hand.
- Ammonia and nitrile smell: eye and throat irritation like charcoal-making [S42]. The operator stands upwind, never leans over the vent.

## 5. Hot char and dust

- Char is unloaded cold (<60 °C) into steel buckets, never plastic sacks, and left in the open air for a further hour before crushing (freshly made char can self-heat).
- Crushing and sieving make fine dust of calcium phosphate and carbon: FFP2 mask, goggles, wet the floor, work outdoors.
- Washing water contains dissolved organics and is alkaline if NaOH is used (CDN practice) [S5]; it goes to a soak pit, not a stream.
- The first litres through a new filter can be coloured and smell; they are discarded [S7].

## 6. Sealed-vessel and mechanical

- The retort is **not** a pressure vessel and must not be treated as one: no valves, no gauges, one open vent. The gasket seals against air ingress, not pressure.
- Loaded retort ~25 kg: two people or the hoist to lower it into the chamber; the chamber lip is 0.8 m above the ground.
- The kiln lid (150 mm of fibre in a drum lid) weighs ~10 kg; hinge it.
- Ceramic fibre: handle with gloves and a dust mask; cut outdoors; do not use after it has been wetted (it loses strength and insulates less). Respirable ceramic fibre is an irritant; the IARC classification of refractory ceramic fibre as possibly carcinogenic (Group 2B) [S53] applies to chronic occupational exposure; this unit exposes people only during build and repair, but the mask rule stands.

## 7. Who must supervise, and the test plan

- **Design review** by a registered engineer (Ghana Institution of Engineering member or equivalent) before fabrication. Points to sign off: retort flange and gasket, vent sizing, element surface load, DC switchgear ratings, earthing, control logic (limit controller independent of the PID).
- **Electrical installation** by a licensed electrician (Energy Commission licence for installation work in Ghana; licence category **UNVERIFIED**), with a written inspection record.
- **Commissioning tests** run by the engineer with the operator present, in this order:
  1. Cold electrical tests: insulation resistance of the element to the drum (>1 MΩ), earth continuity, isolator and E-stop function, limit controller trips at 850 °C (test by lowering its setpoint).
  2. Empty-retort heat run to 500 °C, then 700 °C: check skin temperatures, controller tuning, no smoke from fibre binders (new fibre blankets smoke once).
  3. First bone batch at 450 °C with the engineer present; log TC1/TC2/TC3 every 15 min; light the flare; measure CO at the operator position; record the cooling curve.
  4. Batches at 550 °C and 650 °C; samples of each to the laboratory (design.md section 11).
  5. Only after the lab result fixes the setpoint: production and distribution of filters.
- **Local Fire Service** (Ghana National Fire Service district office) informed of the site and invited to the first heat run; their advice on the fence, the extinguisher and the flare incorporated.
- **Water quality**: treated water from the first filters tested for fluoride, pH and bacteria by the laboratory before people drink it; retest every 3–6 months (CDN practice [S6]).

## 8. Things that must never be done

- Never valve, cap or block the vent.
- Never open the retort above 60 °C.
- Never pull a connector or touch an element terminal with the isolator on.
- Never run the kiln without the limit controller wired.
- Never char inside a building or within 50 m of a house.
- Never leave the kiln unattended while the flare is burning.
- Never use a scrap gas cylinder as a retort [S43].
