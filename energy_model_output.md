# energy_model.py: recorded output

Generated on 15 October 2026 with `python3 energy_model.py` (design case) and `python3 energy_model.py --setpoint 500` (comparison). Pure Python 3, no packages; runtime about 35 s each. Re-run after changing any assumption in the script header.

## Design case: 10 kg bone, 650 °C at bed centre, 2 h hold, PV-direct

```text
==============================================================================
SOLAR BONE-CHAR KILN ENERGY MODEL  --  Tamale, Northern Region, Ghana (9.4 N, 0.84 W)
==============================================================================
Batch: 10 kg bone | bone setpoint 650 C at bed centre | hold 2.0 h | control: PV direct + SSR chopper

KILN GEOMETRY (derived from batch size)
  retort: inner dia 250 mm x 449 mm tall, 3 mm steel, mass 13.8 kg, bed volume 20 L
  heater gap 30 mm; insulation 50 mm @ 128 kg/m3 + 100 mm @ 64 kg/m3 = 150 mm, 13.3 kg fibre
  outer shell: dia 610 mm x 809 mm (fits inside a 200 L drum: 572 x 851 mm)

STATIC ENERGY BUDGET PER BATCH (closed form, hold 2.0 h, ramp ~2.5 h)
| item              |  kWh | share |
|-------------------|------|-------|
| bone water        | 0.83 |  12 % |
| bone organics     | 0.61 |   9 % |
| bone mineral      | 0.86 |  12 % |
| retort steel      | 1.38 |  20 % |
| heater cavity     | 0.38 |   5 % |
| insulation stored | 1.48 |  21 % |
| conduction loss   | 1.50 |  21 % |
| TOTAL             | 7.03 | 100 % |
  steady conduction loss at hot face 710 C: 460 W

PV ARRAY SIZING  (candidate arrays of 550 Wp modules; module: 550 Wp mono PERC, 144 half-cells (LONGi LR5-72HBD-550M class))
| array | modules |  kWp | Vmp / Imp (STC) | Voc cold | R elem ohm | Aug mean day OK? | hold h | kWh in | Apr mean day OK? | hold h |
|-------|---------|------|-----------------|----------|------------|------------------|--------|--------|------------------|--------|
| 2s2p  |       4 | 2.20 |     84 V / 26 A |    104 V |       5.12 |               NO |    0.3 |    6.8 |              yes |    3.9 |
| 3s2p  |       6 | 3.30 |    126 V / 26 A |    155 V |       7.67 |              yes |    3.9 |    7.6 |              yes |    4.0 |
| 2s3p  |       6 | 3.30 |     84 V / 39 A |    104 V |       3.41 |              yes |    3.9 |    7.6 |              yes |    4.0 |
| 4s2p  |       8 | 4.40 |    168 V / 26 A |    207 V |       8.95 |              yes |    4.0 |    7.6 |              yes |    4.0 |
-> DESIGN ARRAY: 3s2p = 6 modules = 3.30 kWp, element 7.67 ohm (hot)  [Rmpp at STC = 4.80 ohm; a higher R suits the hazy, hot days that size the system]
   string Voc (STC) 149 V, cold-morning Voc (10 C) 155 V  -> SSR, contactor and isolator must be rated above this
   'hold h' = hours the bed centre spends within 20 K of setpoint, including the coast after the heater stops at 2.0 h of hold.

ELEMENT RESISTANCE CHOICE for 3s2p (fixed resistance, no MPPT): energy the element can take on the mean Aug day
| R / Rmpp(STC) | R ohm | kWh on Aug day | P at 1000 W/m2, 30 C amb (vs MPP) | V / I at 1000 W/m2 | P at 500 W/m2 (vs MPP) |           |
|---------------|-------|----------------|-----------------------------------|--------------------|------------------------|-----------|
|           1.0 |  4.80 |            7.0 |                       2841 (98 %) |     117 V / 24.3 A |             957 (65 %) |           |
|           1.2 |  5.76 |            7.7 |                       2589 (89 %) |     122 V / 21.2 A |            1144 (78 %) |           |
|           1.4 |  6.71 |            7.9 |                       2326 (80 %) |     125 V / 18.6 A |            1314 (90 %) |           |
|           1.6 |  7.67 |            8.1 |                       2095 (72 %) |     127 V / 16.5 A |            1430 (98 %) | <- chosen |
|           1.8 |  8.63 |            8.1 |                       1899 (65 %) |     128 V / 14.8 A |           1462 (100 %) |           |
|           2.0 |  9.59 |            8.2 |                       1734 (60 %) |     129 V / 13.4 A |            1432 (98 %) |           |
  A resistance above Rmpp(STC) matches the array better on the hazy, hot days that size the system; at full sun the
  element then runs below MPP, which does not matter because the controller would throttle it anyway.

DESIGN-DAY SIMULATION, chosen array, mean day of each month (half-sine irradiance = monthly PSH)
| month | PSH NASA | PSH PVGIS | soil | reach (h) | hold total (h) | batch OK | kWh heater | couple | used | cav max C | PSH min | days OK | batches |
|-------|----------|-----------|------|-----------|----------------|----------|------------|--------|------|-----------|---------|---------|---------|
| Jan   |     5.20 |      6.27 | 0.85 |      13.4 |            4.0 |      yes |        7.6 |   93 % | 69 % |       703 |    3.67 |    99 % |      27 |
| Feb   |     5.42 |      6.72 | 0.85 |      13.3 |            4.0 |      yes |        7.6 |   92 % | 68 % |       703 |    3.70 |    98 % |      24 |
| Mar   |     5.70 |      6.54 | 0.95 |      12.8 |            4.0 |      yes |        7.6 |   91 % | 61 % |       704 |    3.52 |    98 % |      27 |
| Apr   |     5.86 |      6.56 | 0.95 |      12.7 |            4.0 |      yes |        7.6 |   90 % | 60 % |       704 |    3.55 |    95 % |      26 |
| May   |     5.74 |      6.16 | 0.95 |      12.7 |            4.0 |      yes |        7.6 |   92 % | 62 % |       704 |    3.61 |    96 % |      27 |
| Jun   |     5.17 |      5.56 | 0.95 |      13.1 |            4.0 |      yes |        7.6 |   94 % | 66 % |       704 |    3.61 |    90 % |      26 |
| Jul   |     4.66 |      4.93 | 0.95 |      13.5 |            3.9 |      yes |        7.6 |   93 % | 71 % |       703 |    3.61 |    84 % |      26 |
| Aug   |     4.46 |      4.97 | 0.95 |      13.7 |            3.9 |      yes |        7.6 |   92 % | 72 % |       702 |    3.58 |    78 % |      24 |
| Sep   |     4.74 |      5.15 | 0.95 |      13.4 |            3.9 |      yes |        7.6 |   93 % | 69 % |       703 |    3.55 |    84 % |      25 |
| Oct   |     5.51 |      5.94 | 0.95 |      12.9 |            4.0 |      yes |        7.6 |   92 % | 62 % |       704 |    3.49 |    96 % |      27 |
| Nov   |     5.53 |      6.19 | 0.90 |      13.1 |            4.0 |      yes |        7.6 |   91 % | 63 % |       704 |    3.58 |    99 % |      26 |
| Dec   |     5.21 |      6.04 | 0.85 |      13.4 |            4.0 |      yes |        7.6 |   93 % | 69 % |       703 |    3.67 |   100 % |      27 |
  PSH = kWh/m2/day horizontal. 'reach' = solar time when bed centre first reaches setpoint-20 K.
  'couple' = energy the fixed-resistance element can draw / energy at the array's maximum power point (direct-coupling efficiency).
  'used' = heater energy / MPP energy: the rest is thrown away once the cavity is at setpoint or the hold is complete.
  'PSH min' = smallest daily irradiation that still completes the batch; 'days OK' = share of real days
  2019-2024 (NASA POWER daily) above it; 'batches' capped at 6 working days/week.

ANNUAL: ~310 batches/yr, ~1973 kg bone char/yr (6.4 kg char per batch = 64 % of bone mass, cf. 62 % charred-whole-bone yield reported by Jacobsen & Dahi [S12])
IMPACT (design capacity 2.0 mg F/g, raw 3.0 mg/L -> 1.0 mg/L): 1000 L/kg char -> 6375 L per batch -> one batch supplies 71 people for a month at 3 L/person/day
  (field capacities of 0.5-1 mg/g would halve or quarter this; lab testing required, see open questions)

TEMPERATURE TRACE, mean Aug day (worst month), every 30 min (solar time)
| time h | G W/m2 | P elem W | cavity C | retort C | bed edge C | bed centre C | skin C |
|--------|--------|----------|----------|----------|------------|--------------|--------|
|    6.5 |     95 |        0 |       31 |       31 |         31 |           31 |     31 |
|    7.0 |    165 |      151 |       42 |       31 |         31 |           31 |     31 |
|    7.5 |    233 |      302 |       87 |       42 |         36 |           31 |     31 |
|    8.0 |    298 |      493 |      137 |       66 |         54 |           32 |     31 |
|    8.5 |    357 |      710 |      189 |      107 |         85 |           36 |     31 |
|    9.0 |    410 |      935 |      241 |      153 |        108 |           46 |     32 |
|    9.5 |    457 |     1139 |      285 |      197 |        135 |           60 |     32 |
|   10.0 |    497 |     1301 |      345 |      284 |        235 |           76 |     33 |
|   10.5 |    528 |     1413 |      412 |      366 |        308 |           91 |     34 |
|   11.0 |    551 |     1482 |      482 |      450 |        397 |           98 |     35 |
|   11.5 |    564 |     1520 |      556 |      534 |        483 |          110 |     37 |
|   12.0 |    569 |     1532 |      630 |      614 |        568 |          203 |     39 |
|   12.5 |    564 |     1177 |      695 |      686 |        650 |          364 |     42 |
|   13.0 |    551 |      712 |      700 |      697 |        680 |          522 |     46 |
|   13.5 |    528 |      575 |      702 |      700 |        692 |          613 |     49 |
|   14.0 |    497 |      505 |      702 |      702 |        697 |          658 |     50 |
|   14.5 |    457 |      466 |      702 |      702 |        700 |          680 |     51 |
|   15.0 |    410 |      440 |      701 |      701 |        700 |          691 |     51 |
|   15.5 |    357 |      416 |      698 |      699 |        699 |          696 |     51 |
|   16.0 |    297 |        0 |      664 |      668 |        676 |          696 |     51 |
|   16.5 |    233 |        0 |      631 |      636 |        645 |          682 |     50 |
|   17.0 |    165 |        0 |      604 |      608 |        617 |          659 |     49 |
|   17.5 |     95 |        0 |      579 |      583 |        592 |          633 |     48 |
|   18.0 |     22 |        0 |      311 |      335 |        403 |          596 |     46 |
|   18.5 |      0 |        0 |      180 |      209 |        262 |          483 |     43 |
|   19.0 |      0 |        0 |      122 |      150 |        188 |          387 |     39 |
|   19.5 |      0 |        0 |       91 |      116 |        144 |          315 |     37 |
|   20.0 |      0 |        0 |       74 |      100 |        129 |          255 |     35 |
|   20.5 |      0 |        0 |       66 |       92 |        119 |          209 |     34 |
|   21.0 |      0 |        0 |       59 |       85 |        109 |          176 |     33 |
|   21.5 |      0 |        0 |       54 |       79 |        100 |          153 |     32 |
  heater off at 15.7 h solar time; cooling ports opened 2 h later; retort and char below 100 C 12 h after heater-off (about 4:00 next day)
  for comparison, with the cooling ports closed the retort takes more than 40 h to drop below 100 C -> a batch every day would be impossible; the cooling ports are a required feature.
  -> open the retort only the next morning after checking the retort thermocouple reads below 60 C.

HEATING ELEMENT (Kanthal A-1, total 7.67 ohm hot, design power 2906 W = worst-case element power +10 %)
| wire dia mm | length m | surface load W/cm2 | mass kg |           |
|-------------|----------|--------------------|---------|-----------|
|         2.0 |     16.3 |               2.84 |    0.36 | too hot   |
|         2.5 |     25.5 |               1.45 |    0.89 | <- choose |
|         3.0 |     36.7 |               0.84 |    1.84 | ok        |
|         3.5 |     49.9 |               0.53 |    3.41 | ok        |
|         4.0 |     65.2 |               0.35 |    5.82 | ok        |
  Limit used: 2.5 W/cm2 (Kanthal gives 3-4 W/cm2 for spirals at 1000 C furnace temperature [S27]).
  Split into two equal coils in series (top and bottom halves of the cavity) so one spare coil fits any position.
  Switching: array Isc 28.0 A -> SSR, fuse and contactor sized for >= 35 A and >= 186 V DC (1.25 x Isc, 1.2 x cold Voc).

DIRECT COUPLING vs MPPT, same array, mean Aug day:
  direct: heater 7.6 kWh (92 % of MPP energy), hold 3.9 h
  MPPT  : heater 7.6 kWh (95 % of MPP energy), hold 3.9 h
  (the chopper controller throttles the heater once the cavity is at setpoint, so both cases are capped by demand)

SCALING (same insulation build-up, smallest array that passes the mean August day, 2 h hold)
| bone kg | retort mm | static kWh | loss W | array | kWp | kWh/batch (Aug) | kWh per kg char |
|---------|-----------|------------|--------|-------|-----|-----------------|-----------------|
|       5 | 198 x 357 |        4.5 |    334 |  2s2p | 2.2 |             4.7 |            1.49 |
|      10 | 250 x 449 |        7.0 |    460 |  3s2p | 3.3 |             7.6 |            1.19 |
|      20 | 315 x 566 |       11.4 |    646 |  4s2p | 4.4 |            12.2 |            0.96 |
|      40 | 350 x 915 |       19.8 |    991 |  3s5p | 8.2 |            21.4 |            0.84 |
  Larger batches are more energy-efficient per kg because insulation loss and stored heat grow slower than the load.
  Above ~20 kg the bed centre lags badly (packed bone conducts poorly); use two retorts or an annular retort instead.

ASSUMPTION TAGS [Sn] are resolved in sources.md. Items marked UNVERIFIED must be confirmed before procurement.
```

## Comparison: 10 kg bone, 500 °C at bed centre, 2 h hold, PV-direct

```text
==============================================================================
SOLAR BONE-CHAR KILN ENERGY MODEL  --  Tamale, Northern Region, Ghana (9.4 N, 0.84 W)
==============================================================================
Batch: 10 kg bone | bone setpoint 500 C at bed centre | hold 2.0 h | control: PV direct + SSR chopper

KILN GEOMETRY (derived from batch size)
  retort: inner dia 250 mm x 449 mm tall, 3 mm steel, mass 13.8 kg, bed volume 20 L
  heater gap 30 mm; insulation 50 mm @ 128 kg/m3 + 100 mm @ 64 kg/m3 = 150 mm, 13.3 kg fibre
  outer shell: dia 610 mm x 809 mm (fits inside a 200 L drum: 572 x 851 mm)

STATIC ENERGY BUDGET PER BATCH (closed form, hold 2.0 h, ramp ~2.5 h)
| item              |  kWh | share |
|-------------------|------|-------|
| bone water        | 0.83 |  15 % |
| bone organics     | 0.57 |  10 % |
| bone mineral      | 0.65 |  12 % |
| retort steel      | 1.06 |  19 % |
| heater cavity     | 0.30 |   5 % |
| insulation stored | 1.16 |  21 % |
| conduction loss   | 0.94 |  17 % |
| TOTAL             | 5.52 | 100 % |
  steady conduction loss at hot face 560 C: 290 W

PV ARRAY SIZING  (candidate arrays of 550 Wp modules; module: 550 Wp mono PERC, 144 half-cells (LONGi LR5-72HBD-550M class))
| array | modules |  kWp | Vmp / Imp (STC) | Voc cold | R elem ohm | Aug mean day OK? | hold h | kWh in | Apr mean day OK? | hold h |
|-------|---------|------|-----------------|----------|------------|------------------|--------|--------|------------------|--------|
| 2s2p  |       4 | 2.20 |     84 V / 26 A |    104 V |       4.48 |              yes |    4.2 |    5.9 |              yes |    4.4 |
| 3s2p  |       6 | 3.30 |    126 V / 26 A |    155 V |       6.71 |              yes |    4.4 |    6.0 |              yes |    4.4 |
-> DESIGN ARRAY: 2s2p = 4 modules = 2.20 kWp, element 4.48 ohm (hot)  [Rmpp at STC = 3.20 ohm; a higher R suits the hazy, hot days that size the system]
   string Voc (STC) 100 V, cold-morning Voc (10 C) 104 V  -> SSR, contactor and isolator must be rated above this
   'hold h' = hours the bed centre spends within 20 K of setpoint, including the coast after the heater stops at 2.0 h of hold.

ELEMENT RESISTANCE CHOICE for 2s2p (fixed resistance, no MPPT): energy the element can take on the mean Aug day
| R / Rmpp(STC) | R ohm | kWh on Aug day | P at 1000 W/m2, 30 C amb (vs MPP) | V / I at 1000 W/m2 | P at 500 W/m2 (vs MPP) |           |
|---------------|-------|----------------|-----------------------------------|--------------------|------------------------|-----------|
|           1.0 |  3.20 |            4.6 |                       1894 (98 %) |      78 V / 24.3 A |             638 (65 %) |           |
|           1.2 |  3.84 |            5.5 |                       1726 (89 %) |      81 V / 21.2 A |             763 (78 %) |           |
|           1.4 |  4.48 |            5.9 |                       1551 (80 %) |      83 V / 18.6 A |             876 (90 %) | <- chosen |
|           1.6 |  5.12 |            6.0 |                       1397 (72 %) |      85 V / 16.5 A |             953 (98 %) |           |
|           1.8 |  5.76 |            6.1 |                       1266 (65 %) |      85 V / 14.8 A |            975 (100 %) |           |
|           2.0 |  6.39 |            6.1 |                       1156 (60 %) |      86 V / 13.4 A |             955 (98 %) |           |
  A resistance above Rmpp(STC) matches the array better on the hazy, hot days that size the system; at full sun the
  element then runs below MPP, which does not matter because the controller would throttle it anyway.

DESIGN-DAY SIMULATION, chosen array, mean day of each month (half-sine irradiance = monthly PSH)
| month | PSH NASA | PSH PVGIS | soil | reach (h) | hold total (h) | batch OK | kWh heater | couple | used | cav max C | PSH min | days OK | batches |
|-------|----------|-----------|------|-----------|----------------|----------|------------|--------|------|-----------|---------|---------|---------|
| Jan   |     5.20 |      6.27 | 0.85 |      14.3 |            4.3 |      yes |        5.9 |   91 % | 75 % |       552 |    4.22 |    97 % |      27 |
| Feb   |     5.42 |      6.72 | 0.85 |      14.2 |            4.4 |      yes |        5.9 |   92 % | 74 % |       552 |    4.25 |    96 % |      24 |
| Mar   |     5.70 |      6.54 | 0.95 |      13.6 |            4.4 |      yes |        5.9 |   93 % | 66 % |       554 |    4.05 |    95 % |      27 |
| Apr   |     5.86 |      6.56 | 0.95 |      13.5 |            4.4 |      yes |        6.0 |   93 % | 65 % |       554 |    4.08 |    95 % |      26 |
| May   |     5.74 |      6.16 | 0.95 |      13.6 |            4.4 |      yes |        6.0 |   93 % | 67 % |       554 |    4.14 |    91 % |      27 |
| Jun   |     5.17 |      5.56 | 0.95 |      14.1 |            4.4 |      yes |        6.0 |   91 % | 71 % |       553 |    4.17 |    82 % |      24 |
| Jul   |     4.66 |      4.93 | 0.95 |      14.6 |            4.3 |      yes |        5.9 |   85 % | 76 % |       550 |    4.17 |    70 % |      22 |
| Aug   |     4.46 |      4.97 | 0.95 |      14.9 |            4.2 |      yes |        5.9 |   83 % | 77 % |       548 |    4.14 |    66 % |      20 |
| Sep   |     4.74 |      5.15 | 0.95 |      14.4 |            4.3 |      yes |        6.0 |   87 % | 74 % |       551 |    4.08 |    73 % |      22 |
| Oct   |     5.51 |      5.94 | 0.95 |      13.8 |            4.4 |      yes |        6.0 |   93 % | 67 % |       554 |    4.02 |    93 % |      27 |
| Nov   |     5.53 |      6.19 | 0.90 |      13.9 |            4.4 |      yes |        6.0 |   93 % | 69 % |       554 |    4.11 |    99 % |      26 |
| Dec   |     5.21 |      6.04 | 0.85 |      14.3 |            4.3 |      yes |        5.9 |   91 % | 75 % |       552 |    4.22 |    99 % |      27 |
  PSH = kWh/m2/day horizontal. 'reach' = solar time when bed centre first reaches setpoint-20 K.
  'couple' = energy the fixed-resistance element can draw / energy at the array's maximum power point (direct-coupling efficiency).
  'used' = heater energy / MPP energy: the rest is thrown away once the cavity is at setpoint or the hold is complete.
  'PSH min' = smallest daily irradiation that still completes the batch; 'days OK' = share of real days
  2019-2024 (NASA POWER daily) above it; 'batches' capped at 6 working days/week.

ANNUAL: ~297 batches/yr, ~1893 kg bone char/yr (6.4 kg char per batch = 64 % of bone mass, cf. 62 % charred-whole-bone yield reported by Jacobsen & Dahi [S12])
IMPACT (design capacity 2.0 mg F/g, raw 3.0 mg/L -> 1.0 mg/L): 1000 L/kg char -> 6375 L per batch -> one batch supplies 71 people for a month at 3 L/person/day
  (field capacities of 0.5-1 mg/g would halve or quarter this; lab testing required, see open questions)

TEMPERATURE TRACE, mean Aug day (worst month), every 30 min (solar time)
| time h | G W/m2 | P elem W | cavity C | retort C | bed edge C | bed centre C | skin C |
|--------|--------|----------|----------|----------|------------|--------------|--------|
|    6.5 |     95 |        0 |       31 |       31 |         31 |           31 |     31 |
|    7.0 |    165 |       88 |       37 |       31 |         31 |           31 |     31 |
|    7.5 |    233 |      176 |       64 |       37 |         34 |           31 |     31 |
|    8.0 |    298 |      288 |       97 |       49 |         43 |           31 |     31 |
|    8.5 |    357 |      415 |      133 |       71 |         60 |           34 |     31 |
|    9.0 |    410 |      550 |      172 |      103 |         85 |           39 |     31 |
|    9.5 |    457 |      680 |      210 |      137 |        104 |           49 |     32 |
|   10.0 |    497 |      795 |      241 |      166 |        122 |           62 |     32 |
|   10.5 |    528 |      886 |      272 |      207 |        173 |           75 |     33 |
|   11.0 |    551 |      950 |      317 |      267 |        228 |           88 |     33 |
|   11.5 |    564 |      987 |      359 |      318 |        275 |           95 |     34 |
|   12.0 |    569 |      999 |      401 |      370 |        331 |           99 |     35 |
|   12.5 |    564 |      987 |      445 |      421 |        383 |          108 |     36 |
|   13.0 |    551 |      951 |      485 |      467 |        433 |          135 |     37 |
|   13.5 |    528 |      889 |      521 |      508 |        480 |          268 |     38 |
|   14.0 |    497 |      606 |      545 |      538 |        519 |          355 |     40 |
|   14.5 |    457 |      432 |      547 |      544 |        533 |          433 |     41 |
|   15.0 |    410 |      347 |      547 |      546 |        540 |          488 |     42 |
|   15.5 |    357 |      292 |      546 |      546 |        543 |          518 |     43 |
|   16.0 |    297 |      248 |      543 |      543 |        543 |          532 |     43 |
|   16.5 |    233 |      178 |      537 |      538 |        539 |          538 |     43 |
|   17.0 |    165 |        0 |      520 |      524 |        528 |          538 |     43 |
|   17.5 |     95 |        0 |      498 |      503 |        508 |          530 |     43 |
|   18.0 |     22 |        0 |      480 |      484 |        490 |          516 |     42 |
|   18.5 |      0 |        0 |      463 |      468 |        474 |          500 |     42 |
|   19.0 |      0 |        0 |      369 |      389 |        436 |          485 |     41 |
|   19.5 |      0 |        0 |      188 |      219 |        271 |          444 |     40 |
|   20.0 |      0 |        0 |      123 |      152 |        189 |          374 |     38 |
|   20.5 |      0 |        0 |       90 |      115 |        143 |          309 |     36 |
|   21.0 |      0 |        0 |       73 |       99 |        129 |          252 |     35 |
|   21.5 |      0 |        0 |       65 |       92 |        118 |          206 |     33 |
  heater off at 16.9 h solar time; cooling ports opened 2 h later; retort and char below 100 C 12 h after heater-off (about 5:00 next day)
  for comparison, with the cooling ports closed the retort takes more than 40 h to drop below 100 C -> a batch every day would be impossible; the cooling ports are a required feature.
  -> open the retort only the next morning after checking the retort thermocouple reads below 60 C.

HEATING ELEMENT (Kanthal A-1, total 4.48 ohm hot, design power 2157 W = worst-case element power +10 %)
| wire dia mm | length m | surface load W/cm2 | mass kg |           |
|-------------|----------|--------------------|---------|-----------|
|         2.0 |      9.5 |               3.61 |    0.21 | too hot   |
|         2.5 |     14.9 |               1.85 |    0.52 | <- choose |
|         3.0 |     21.4 |               1.07 |    1.07 | ok        |
|         3.5 |     29.1 |               0.67 |    1.99 | ok        |
|         4.0 |     38.0 |               0.45 |    3.39 | ok        |
  Limit used: 2.5 W/cm2 (Kanthal gives 3-4 W/cm2 for spirals at 1000 C furnace temperature [S27]).
  Split into two equal coils in series (top and bottom halves of the cavity) so one spare coil fits any position.
  Switching: array Isc 28.0 A -> SSR, fuse and contactor sized for >= 35 A and >= 124 V DC (1.25 x Isc, 1.2 x cold Voc).

DIRECT COUPLING vs MPPT, same array, mean Aug day:
  direct: heater 5.9 kWh (83 % of MPP energy), hold 4.2 h
  MPPT  : heater 6.0 kWh (95 % of MPP energy), hold 4.4 h
  (the chopper controller throttles the heater once the cavity is at setpoint, so both cases are capped by demand)

SCALING (same insulation build-up, smallest array that passes the mean August day, 2 h hold)
| bone kg | retort mm | static kWh | loss W | array | kWp | kWh/batch (Aug) | kWh per kg char |
|---------|-----------|------------|--------|-------|-----|-----------------|-----------------|
|       5 | 198 x 357 |        3.5 |    210 |  2s2p | 2.2 |             3.7 |            1.16 |
|      10 | 250 x 449 |        5.5 |    290 |  2s2p | 2.2 |             5.9 |            0.93 |
|      20 | 315 x 566 |        9.1 |    408 |  3s2p | 3.3 |             9.5 |            0.74 |
|      40 | 350 x 915 |       16.0 |    627 |  4s3p | 6.6 |            16.9 |            0.66 |
  Larger batches are more energy-efficient per kg because insulation loss and stored heat grow slower than the load.
  Above ~20 kg the bed centre lags badly (packed bone conducts poorly); use two retorts or an annular retort instead.

ASSUMPTION TAGS [Sn] are resolved in sources.md. Items marked UNVERIFIED must be confirmed before procurement.
```
