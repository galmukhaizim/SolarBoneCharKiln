# Sources and verification status

Every number used in `design.md`, `energy_model.py`, `bom.md`, `safety.md` and `maintenance.md` carries one of the tags below. Status key:

- **VERIFIED**: read in the primary document (full text or datasheet) during this design study, or retrieved directly from the data provider's API.
- **FROM ABSTRACT / SNIPPET**: the number comes from the paper's abstract, a database record or a search excerpt; the full text was not read. Treat as probably right, confirm before relying on it.
- **UNVERIFIED**: no source found; engineering estimate or assumption. Must be measured or quoted before procurement.

All web material was accessed 15 October 2026.

---

## Bone char: charring conditions and fluoride performance

**[S1]** Medellín-Castillo, N. A., et al. "Bone char as a green sorbent for removing health threatening fluoride from drinking water." Review (Environment International, 2020; ResearchGate record). Used for: optimum charring "in the range 500–700 °C and residence time of 2 h". Status: FROM ABSTRACT / SNIPPET. https://www.researchgate.net/publication/332422508

**[S2]** Rojas-Mayorga, C. K., Bonilla-Petriciolet, A., et al. "Optimization of pyrolysis conditions and adsorption properties of bone char for fluoride removal from water." Journal of Analytical and Applied Pyrolysis 104 (2013) 10–18. Used for: 700 °C optimum in their range; maximum uptake 7.32 mg F/g at 30 °C, pH 7; dehydroxylation of hydroxyapatite above 700 °C; the citation of Kaseva's finding that treatment above 600 °C may damage the apatite structure. Status: FROM ABSTRACT (ScienceDirect returned 403 to the fetch; abstract text from search excerpt). https://www.sciencedirect.com/science/article/abs/pii/S0165237013002131

**[S3]** Sawangjang, B., Induvesa, P., Wongrueng, A., et al. "Evaluation of Fluoride Adsorption Mechanism and Capacity of Different Types of Bone Char." International Journal of Environmental Research and Public Health 18(13):6878 (2021). doi:10.3390/ijerph18136878. Used for: 450/550/650 °C × 1/2/3 h matrix; cow bone best at 550 °C for 3 h; capacities 0.497–0.788 mg F/g (reported inconsistently in the paper); bones charred in lidded ceramic cups to limit oxygen; bones crushed to 2–5 cm before charring; citation of Mwaniki (1992) colour/temperature series. Status: VERIFIED (full text read). https://pmc.ncbi.nlm.nih.gov/articles/PMC8297328/

**[S4]** Alkurdi, S. S. A., et al. "Effect of pyrolysis conditions on bone char characterization and its ability for arsenic and fluoride removal." Environmental Pollution (2020). Used for: sheep bone 500–900 °C, 1–2 h, with/without N₂; fluoride removal falls with temperature; 650 °C suggested for fluoride. Status: FROM ABSTRACT / SNIPPET (repository page returned 405). https://research.usq.edu.au/item/v8996/

**[S5]** Catholic Diocese of Nakuru Water Quality and Müller, K. (Eawag). "CDN's experiences in producing bone char." March 2007. Used for: colour/quality rule (grey-brown best, black has organics, white reduced capacity); 10 t kiln with brick/sand walls; "best quality at 400 °C for 1 to 5 days"; "charring at ~500 °C can also lead to good quality bone char, but the charring time at high temperatures should not exceed 2–4 hours"; 10–14 day charring; 80 % high quality / 20 % white; bone price 5 KES/kg; sack price 3000 KES (42 USD) per 60 L; washing with NaOH and CO₂; regeneration process. Status: VERIFIED (PDF text extracted). https://www.eawag.ch/fileadmin/Domain1/Abteilungen/sandec/publikationen/WST/fluoride_charring.pdf

**[S6]** Eawag / CDN. "Household filters" (CDN defluoridation household units). Used for: 20 L bucket with 12 L (~8.4 kg) bone char; ~2 mg F/g bone char design capacity citing Albertus, Bregnhøj and Kongpun (2000); retest after ~6 months; replacement when treated water exceeds 1.5 mg/L; unit costs 1200–1650 KES. Status: VERIFIED (PDF text extracted). https://www.eawag.ch/fileadmin/Domain1/Forschung/Menschen/Trinkwasser/wrq/household_filters.pdf

**[S7]** Dahi, E. "Optimisation of bone char production using the standard defluoridation capacity procedure." Fluoride 48(1):29–36 (2015). Used for: firings to ~550 °C in the charcoal-packed furnace; brown retains ~97 %, grey 66 %, white 44 % of black char's SDC; colour change due more to oxygen admission than temperature; black char organoleptic problems and acid wash; SDC procedure (100 mL of 5.00 mg F/L per sample); original bone char "prepared by pure pyrolysis at 700 °C in retorts". Status: VERIFIED (PDF text extracted). https://www.fluorideresearch.org/481/files/FJ2015_v48_n1_p029-036_sfs.pdf

**[S8]** Jacobsen, P. and Dahi, E. "Charcoal packed furnace for low-tech charring of bone." Proceedings of the 2nd International Workshop on Fluorosis Prevention and Defluoridation of Water, Nazreth, Ethiopia, 1997, pp. 151–155. Used for: oil-drum furnace; "80 kg of raw bone and 6 kg of charcoal are used for production of 50 kg of charred whole bones", yielding ~30 kg of useful grains; gases burned without admitting oxygen to the charring chamber. Status: FROM ABSTRACT (DTU Orbit record). https://orbit.dtu.dk/en/publications/charcoal-packed-furnace-for-low-tech-charring-of-bone/

**[S9]** Ibrahim, M. R., Oyetade, J. A., Dalhatou, S., Nikiforov, A., Leys, C., Hilonga, A. "Mitigation of Fluoride Contamination in Drinking Water Supply Sources by Adsorption Using Bone Char: Effects of Mineral and Organic Matrix." Water 16:2991 (2024). doi:10.3390/w16202991. Used for: bovine bone, boiled 3 h, calcined in a muffle furnace at 350/450/550/650 °C for 1–2 h; highest surface area (112 m²/g) and fluoride uptake at 350 °C, 1 h; surface area decreasing with temperature and time. Status: VERIFIED (PDF text extracted). https://mdpi-res.com/d_attachment/water/water-16-02991/article_deploy/water-16-02991.pdf

**[S45]** Kaseva, M. E. "Optimization of regenerated bone char for fluoride removal in drinking water: a case study in Tanzania." Journal of Water and Health (2006). Used for: regeneration optimum 500 °C for 2 h; the ">600 °C may damage apatite" statement as cited in [S2]. Status: FROM ABSTRACT / SNIPPET. https://www.researchgate.net/publication/7174813

**[S46]** Mwaniki, D. L. "Fluoride sorption characteristics of different grades of bone charcoal, based on batch tests." Journal of Dental Research (1992), as cited in [S3]: black (350 °C), grey (450 °C), white (600 °C), black best. Also Mwaniki, Simwa and Manji, East African Medical Journal (1990): ~2.5 mg F/g; Mwaniki and Nagelkerke, column kinetics: 1.8–2.2 mg F/g. Status: FROM CITATIONS / SNIPPETS. https://ircwash.org/node/39118

**[S47]** University of Johannesburg / Groundwater for Sustainable Development (2023). "Bench-scale integrated bone and biochar bed treatment of geogenic fluoride contaminated groundwater from Bongo in Ghana." Cattle bone char alone removed 91.4 % of fluoride from 3.6 mg/L water in column tests. Status: FROM ABSTRACT. https://pure.uj.ac.za/en/publications/bench-scale-integrated-bone-and-biochar-bed-treatment-of-geogenic/

## Bone composition, yield and thermal properties

**[S10]** "Studies on the main chemical composition of bones." Agricultural and Food Science (Finland), 1965. Twenty cow femurs: fat 33.6 % (26.9–38.9), protein 17.2 % (15.0–21.6), ash 34.8 % (30.0–39.9), water 14.4 % (11.3–16.0). Status: FROM SNIPPET. https://journal.fi/afs/article/view/71628

**[S11]** Hydroxyapatite 60–70 wt % of bone, remainder collagen (Taylor & Francis chapter, 10.1201/b14723-8); ~70 % inorganic phase in mature bone (Raman spectroscopy thesis abstract). Status: FROM SNIPPETS.

**[S12]** Char yield and thermal decomposition: [S8] gives 50 kg charred whole bone from 80 kg raw (62.5 %); a Kenyan bone-briquette study reports 80 % product yield (basis unclear); thermogravimetric work on bovine cortical bone shows organic loss 200–600 °C and mineral loss above 600 °C (USQ record, "Analysis of heat-treated bovine cortical bone by thermal gravimetric and nanoindentation"); material heated above 600 °C is "pure hydroxyapatite" while below 600 °C is bone char retaining degraded organics (KTU Materials Science). The model's 64 % yield (55 % mineral + 25 % of 35 % organics as fixed carbon) and the assumed zero net pyrolysis enthalpy are **UNVERIFIED** engineering assumptions bracketed by these figures. https://research.usq.edu.au/item/q26z5/ ; https://matsc.ktu.lt/index.php/MatSc/article/view/21219/12848

**[S13]** Dachs, E., et al. "Heat capacity and entropy of hydroxyapatite" (Physics and Chemistry of Minerals, 2021; doi:10.1007/s00269-021-01167-1). Calorimetric Cp of synthetic OH-apatite 5–764 K; evaluating their 298–442 K polynomial gives ~379 J/mol·K per Ca₅(PO₄)₃OH, i.e. ~758 J/mol·K per Ca₁₀ formula (1004 g/mol) = 0.755 kJ/kg·K at 298 K. The model's mean of 0.90 kJ/kg·K over 25–700 °C assumes the usual rise with temperature and is **UNVERIFIED**. Status: FROM SNIPPET (polynomial coefficients read from a garbled extract; check against the paper).

**[S14]** Standard engineering property values: mild steel Cp 0.46 kJ/kg·K at 20 °C rising to ~0.7 at 600 °C (mean 0.55 used); density 7850 kg/m³; water Cp 4.18 kJ/kg·K; latent heat of vaporisation 2257 kJ/kg; proteins/fats Cp 1.3–2.0 kJ/kg·K (1.5 used); charcoal Cp ~1.0 kJ/kg·K. Reference-table values (e.g. The Engineering ToolBox), not re-verified for this study. Status: standard data.

**[S15]** [S6]: 12 L of CDN bone char weighs ~8.4 kg, i.e. ~700 kg/m³ bulk density for washed 0.63–2 mm char. The model's 500 kg/m³ for 20–50 mm raw bone pieces is **UNVERIFIED**.

**[S16]** Effective thermal conductivity of a packed bed of bone pieces, 0.30 W/m·K: **UNVERIFIED** assumption (packed beds of loose organic solids are typically 0.1–0.3 W/m·K). The 30 W/m²·K wall-to-bed coefficient is likewise an assumption. Both drive the bed-centre lag and must be measured with TC1/TC2 on the prototype.

## Insulation and heat transfer

**[S17]** Morgan Thermal Ceramics. "Cerablanket and Cerachem blankets" datasheet (Jan 2025). Classification temperature 1260 °C, continuous use 1180 °C, melting 1760 °C; densities 64/96/128/160 kg/m³; thermal conductivity (ASTM C201), W/m·K, 64 kg/m³: 0.06/0.11/0.19/0.31/0.45 at 200/400/600/800/1000 °C; 128 kg/m³: 0.05/0.08/0.13/0.19/0.27. Status: VERIFIED (PDF text extracted). https://www.morganthermalceramics.com/media/3993/cerablanket_cerchem-blankets_eng.pdf

**[S18]** Specific heat of alumina-silica fibre blanket 0.27 Btu/lb·°F (= 1.13 kJ/kg·K): Morgan Kaowool and Unifrax Durablanket S listings at Distribution International. Status: FROM DISTRIBUTOR LISTING. https://shop.distributioninternational.com/refractories/ceramic-fiber/ceramic-fiber-blankets/cfbt80504kt

**[S30]** Morgan / Murugappa Morgan. "JM insulating firebrick series" datasheet. JM23: density 480 kg/m³ (ASTM C134), classification 1260 °C, cold crushing strength 1 MPa, thermal conductivity 0.14/0.16/0.17 W/m·K at 400/600/800 °C (ASTM C182). Status: VERIFIED (PDF text extracted). https://www.murugappamorgan.com/media/9428/jm-ifb-series_eng.pdf

**[S52]** Insulating firebrick ex-works China US$470–850 per tonne (GoldSupplier, Accio listings). Status: FROM LISTINGS.

**[S19]** Outer-surface combined convection and radiation coefficient ~10 W/m²·K for a vertical surface 20–30 K above ambient; effective emissivity 0.7 for oxidised steel to a refractory cavity; cooling-port draught coefficient 8 W/m²·K: textbook-range engineering values, **UNVERIFIED** for this geometry.

## Solar resource and PV

**[S20]** NASA POWER (Prediction Of Worldwide Energy Resources), Climatology API v2.10.1, point 9.40 N, 0.84 W, 2001–2025 (sources MERRA-2, CERES SYN1deg). Monthly all-sky GHI, clear-sky GHI, clearness index, T2M, T2M_MAX, WS2M; and the Daily API 2019–2024 for the same point (ALLSKY_SFC_SW_DWN, T2M_MAX). Files: `data/nasa_power_climatology_tamale.json`, `data/nasa_power_daily_tamale_2019_2024.csv`. Status: VERIFIED (retrieved directly from the API on 15 Oct 2026). https://power.larc.nasa.gov/

**[S21]** PVGIS 5.3 (European Commission JRC), MRcalc, radiation database PVGIS-SARAH3, 2015–2020, point 9.40 N, 0.84 W, elevation 197 m: monthly horizontal and optimum-tilt (15°) irradiation. File: `data/pvgis_sarah3_monthly_tamale_2015_2020.json`. Status: VERIFIED (retrieved directly from the API). https://re.jrc.ec.europa.eu/pvg_tools/

**[S22]** KNUST MSc thesis (2016), "The effect of settling harmattan dust on photovoltaic modules in Walewale, Northern Ghana": 50 W monocrystalline module, Nov 2014–Feb 2015, settled dust reduced power output by 28.7 % and efficiency by 5.6 %. The model's 0.85 (Dec–Feb) and 0.90 (Nov) soiling factors with weekly cleaning are **UNVERIFIED**. Status: FROM ABSTRACT. https://ir.knust.edu.gh/handle/123456789/9320

**[S23]** Wiring, connector and SSR on-state derate 0.97: engineering allowance consistent with the ~2 % DC wiring loss used in NREL's PVWatts default loss set. Status: standard practice, not site-measured.

**[S24]** AXINAR SolBox: DC MPPT controller feeding PV power directly into a water-heater resistance, stand-alone, up to ~3.5 kW, up to 70 V input, P&O tracking. Used as evidence that the MPPT-to-resistive-load product class exists; the 95 % efficiency in the model is **UNVERIFIED**. https://axinar.com/en?p=7623

**[S50]** Victron Energy community: battery-charging MPPT controllers "are not designed for load diversion" and a resistor as the load defines the operating point; i.e. ordinary MPPT charge controllers cannot be used battery-less on a heater. Status: forum, used only to explain why that option is excluded. https://community.victronenergy.com/t/can-i-use-a-victron-mppt-to-regulate-charge-a-dc-water-heating-element-without-batteries/31316

**[S25]** LONGi Hi-MO 5 LR5-72HBD-550M (and LR5-72HIH-550M) datasheet values via retailer listings (Fronus, sun.store): Pmax 550 W, Voc 49.80 V, Isc 13.99 A, Vmp 41.95 V, Imp 13.12 A, temperature coefficients Pmax −0.340 %/K, Voc −0.265 %/K, Isc +0.050 %/K, 144 half-cells. NOCT 45 °C is the typical value for this class and should be read from the manufacturer's sheet. Status: FROM RETAILER LISTINGS; confirm against the LONGi datasheet. https://fronus.com/products/modules/Longi/Hi-Mo-5/550W/

**[S51]** Direct-coupling theory: for a linear source the delivered power fraction is 4r/(1+r)² with r = R/R_mpp; the model does not use this approximation but solves the single-diode PV equation (series resistance neglected, ideality factor fitted so that STC maximum power equals the datasheet value) against the load line by bisection. Author's derivation, documented in `energy_model.py`.

## Heating element and control hardware

**[S26]** Kanthal. "Kanthal A-1" material datasheet: FeCrAl alloy, max continuous operating temperature in air 1400 °C, resistivity 1.45 Ω·mm²/m at 20 °C, density 7.10 g/cm³, temperature factor of resistivity 1.02 at 600–700 °C; "Kanthal elements have a life 2–4 times the life of Nichrome when operated in air at the same temperature" (Kanthal ferritic alloys page). Status: VERIFIED (datasheet page read). https://www.kanthal.com/en/products/material-datasheets/wire/resistance-heating-wire-and-resistance-wire/kanthal-a-1/

**[S27]** Kanthal. "Key data for Kanthal elements": spirals on ceramic tubes or in grooves, 3–4 W/cm² maximum surface load at 1000 °C furnace temperature; worked example 3.98 W/cm² at 1106 °C element temperature. The model uses 2.5 W/cm² as a conservative design limit. Status: FROM SNIPPET of Kanthal knowledge-hub page. https://www.kanthal.com/knowledge-hub/heating-material-knowledge/key-data-for-kanthal-elements/

**[S49]** Kanthal A1 wire price: Indian B2B listings ₹1,500–2,000/kg (IndiaMART), i.e. roughly US$18–24/kg; genuine Kanthal from European distributors higher. Status: FROM LISTINGS, undated. https://m.indiamart.com/impcat/kanthal-wire.html

**[S31]** University of Cambridge, Department of Materials Science, thermocouple pages: mineral-insulated type K in Inconel 600 usable to 1200 °C; drift after ~1000 h at 1200 °C; contamination from stainless or Inconel sheaths causes large drifts above 1000 °C; moisture accelerates it. Status: VERIFIED (page excerpt). https://www.msm.cam.ac.uk/utc/thermocouple/pages/DriftInTypeKMIMSThermocouples.html

**[S32]** DC solid-state relays: Celduc SCM series 100 A, 2–200 V DC load, 4.5–32 V control (RS Components); Teledyne S20DC100 100 A, 0–130 V DC operating, £166.64 (RS indicative price); Crydom D1D100 100 A, 100 V DC. Status: FROM DISTRIBUTOR LISTINGS. https://ie.rs-online.com/web/p/solid-state-relays/4990828

**[S37]** REX-C100 PID controller kits with 40 A SSR and K probe: US$36–55 on marketplaces; default range 0–400 °C adjustable, supply 100–240 V AC; the bundled SSR-40DA is DC-control/AC-load and unsuitable for the DC heater. Status: FROM LISTINGS. https://www.manomano.co.uk/p/rex-c100-pid-temperature-controller-40-a-solid-state-relay-k-gd-thermocouple-224264912

## Ghana context, prices and standards

**[S28]** Fluoride in Northern Ghana groundwater: Sunkari et al. (2018) Bongo district wells 1.71–4.0 mg/L vs 0.3–0.8 mg/L in Sekyere South; Gushegu district (Applied Water Science, 2015) up to 1.97 mg/L with 53 % of samples above the WHO guideline; Araya et al. (2022, Eawag) probability model: north-east Ghana 50–90 % exceedance probability; Heliyon review (2024) nationwide 0.05–13.29 mg/L. Status: FROM ABSTRACTS. https://link.springer.com/doi/10.1007/s13201-015-0348-1 ; https://eawag.ch/en/department/wut/main-focus/contaminant-hydrology/how-widespread-is-fluoride-contamination-of-ghanas-groundwater

**[S44]** Ghana News Agency: CSIR Water Research Institute and Eawag finding that about 920,000 people in Northern Ghana are exposed to fluoride-contaminated water; districts named include Karaga, Gushiegu and Mion; CSIR-WRI plans a local treatment. Whether CSIR-WRI's Tamale office runs fluoride analyses is **UNVERIFIED**. Status: FROM NEWS SNIPPET (undated). https://gna.org.gh/?p=207977

**[S29]** WHO Guidelines for Drinking-water Quality: fluoride guideline value 1.5 mg/L. Status: standard reference. Ghana Standards Authority GS 175 drinking-water standard assumed to adopt 1.5 mg/L: **UNVERIFIED**.

**[S33]** PV module prices in Ghana: Jiji.com.gh listings, 570 W mono panel GHS 1,360 (Achimota), 560–620 W panel GHS 1,900 (Spintex); Tonaton mid-range 330–410 W panels GHS 880–1,020; vendor guides quote GHS 6–10/W (Electricons) and GHS 900–2,100 per panel (TTT Solar). Status: FROM MARKETPLACE LISTINGS, asking prices. https://jiji.com.gh/272-solar-panels

**[S34]** Exchange rate: Bank of Ghana interbank GHS 11.76 buying / 11.78 selling per US$ on 13 Oct 2026; forex bureaus 12.00/12.30 (Modern Ghana daily forex report). Status: VERIFIED (news report). https://www.modernghana.com/news/1535665/october-13-cedi-sells-at-ghs1230-on-forex-market.amp

**[S35]** PURC electricity tariff review effective 1 April 2026: non-residential 0–300 kWh 177.75 GHp/kWh, 301+ kWh 216.49 GHp/kWh. Status: FROM NEWS REPORT (allAfrica, March 2026). https://allafrica.com/stories/202603160454.html

**[S36]** Ghana electrification 89 % in 2024, with the unconnected 11 % concentrated in northern rural areas (Ecofin Agency); earlier regional figures 44 % Northern Region (2014). Status: FROM NEWS / REPORT SNIPPETS. https://www.ecofinagency.com/news-industry/0110-49192-ghana-reaches-89-electrification-aims-for-99-by-2030

**[S38]** Day length at Tamale: ~11 h 36 min in early December, ~12 h 38 min in late June/July (timeanddate.com, time.now). The model computes day length from solar geometry (lat 9.4°) and agrees within minutes. Status: VERIFIED (astronomical). https://www.timeanddate.com/astronomy/ghana/tamale

**[S43]** Ghana National Fire Service: old, rusted or expired LPG cylinders are hazardous waste; do not collect or cut them (Ghanaian Times). Status: VERIFIED (news report). https://ghanaiantimes.com.gh/dont-use-refurbished-lpg-cylinders-gnfs/

**[S48]** Ceramic-fibre blanket prices: Alibaba listings exist for 128 kg/m³ blanket with conductivity 0.15 W/m·K at 600 °C, but prices were not captured; BOM figures of US$60–180 per roll are **UNVERIFIED** estimates. No Ghanaian stockist was found.

## Gases, emissions and health

**[S39]** FAO. "Industrial charcoal making" (FAO Forestry Paper 63), chapter on safety: carbon monoxide present in retorts and bins just cooled down; ventilate before entry; air leaks into cooling bins produce CO. Gasworks practice text: retort explosions from CO/air mixtures entering a setting below ignition temperature. Status: VERIFIED (page excerpts). https://www.fao.org/3/X5555E/x5555e06.htm

**[S40]** Bone pyrolysis gases: bovine and porcine bone release mainly 350–600 °C with CO₂ and NH₃ among the gases, porcine bone more CH₄/C₂H₄/C₂H₆ from fat (Chinese agricultural engineering journal record); alkyl nitriles, alkanes, alkenes and aromatics among bone-burning products (Strathclyde thesis); for protein-rich feedstock pyrolysed at 520–700 °C most gas-phase N is N₂, then NH₃, with HCN 1–3 % (dairy sludge proxy, UC3M). Status: FROM ABSTRACTS / SNIPPETS; no complete gas analysis for cattle bone was found. H₂S not reported in any source found.

**[S41]** University of Bath. "Assessing the environmental impact of bone char production by in-situ measurements" (LCA of a Tanzanian bone char workshop): 1 kg bone char directly generates 3.53 ± 0.16 kg CO₂, 134.57 ± 6.79 g CO and 3.85 ± 0.42 g SO₂; charring gas is the largest contributor to climate and acidification impacts. Status: FROM ABSTRACT. https://researchportal.bath.ac.uk/en/publications/assessing-the-environmental-impact-of-bone-char-production-by-in-/

**[S42]** Systematic review of charcoal production and health (BMJ Open 13:e065914, 2023): incomplete combustion releases noxious smoke; occupational symptoms include headache, eye and throat irritation and cough. Wood charcoal, used only by analogy. Status: FROM ABSTRACT. https://bmjopen.bmj.com/content/13/7/e065914

**[S53]** Refractory ceramic fibre: IARC Group 2B (possibly carcinogenic to humans) for chronic inhalation exposure; standard handling precautions (mask, gloves, wet cutting). Status: general occupational-health knowledge, not re-verified.

---

## Numbers that are UNVERIFIED and must be closed before building

| Item | Where used | How to close |
|---|---|---|
| Operating setpoint (400–700 °C) and hold | design.md §2, model default 650 °C | Lab SDC tests on 450/550/650 °C batches |
| Fluoride capacity of the char in local water | model impact line (2 mg/g) | Column test with village borehole water |
| Bone moisture and organic fraction after sun-drying | model BONE dict | Oven-dry and ash a sample |
| Bulk density of 20–50 mm bone pieces (500 kg/m³) | retort sizing | Weigh a 20 L bucket |
| Packed-bed conductivity and wall-to-bed coefficient | bed-centre lag | Log TC1/TC2 on prototype |
| Char yield (64 %) and pyrolysis enthalpy (0) | energy budget | Weigh in/out; compare measured kWh with model |
| Mean Cp of hydroxyapatite 25–700 °C (0.90) | energy budget | Literature (Dachs 2021 full text) |
| Cooling-port draught coefficient (8 W/m²·K) | overnight cooling | Log cooling curves |
| Soiling with weekly cleaning (0.85 Dec–Feb) | PV sizing | Log array output in Harmattan |
| MPPT controller efficiency (0.95) | option comparison only | Datasheet, if ever considered |
| Element cycle life | BOM wear table | Logbook |
| Thermocouple life at 700–850 °C | BOM wear table | Logbook, monthly checks |
| Retort life, mild steel vs 304 | BOM | Logbook |
| Ceramic fibre, SSR, controller prices and Ghana availability | BOM | Supplier quotes |
| Ghana EPA permit need; GS 175 fluoride limit; electrician licence category | safety.md | Ask EPA, GSA, Energy Commission |
| CSIR-WRI Tamale lab capability | design.md §11 | Ask CSIR-WRI |
| Peak gas evolution rate (tens of L/min) | safety.md vent | Estimate from 2.6 kg volatiles over ~2 h at 400 °C; measure on prototype |
