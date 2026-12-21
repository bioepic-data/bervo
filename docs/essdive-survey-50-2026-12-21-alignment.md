# Alignment with an ESS-DIVE 50-dataset survey (December 21, 2026)

In December 2026, a sixth random survey of **50 public [ESS-DIVE](https://ess-dive.lbl.gov/) datasets** was run with [TROWEL](https://github.com/bioepic-data/trowel), following the five prior surveys ([initial](essdive-survey-alignment.md), [Dec 7 20-dataset](essdive-survey-2026-12-alignment.md), [Dec 9 40-dataset](essdive-survey-40-alignment.md), [Dec 14 40-dataset](essdive-survey-40-2026-12-14-alignment.md), and [Dec 18 40-dataset](essdive-survey-40-2026-12-18-alignment.md)).

To track cumulative coverage as the eligible ESS-DIVE catalogue is exhausted, this survey also introduces a canonical machine-readable tracker at `src/scripts/essdive/surveyed_datasets.tsv` recording all **211 processed and skipped DOIs** across all six surveys (145 from surveys 1–5, 50 sampled here, and 16 skipped candidates without TROWEL-readable tabular files or `contentUrl`).

## Sampling and extraction

- **Catalogue size:** 1,686 public ESS-DIVE packages (queried via DataONE Solr).
- **Eligible pool:** 470 packages with `dateUploaded` on or after `2023-12-21` and publication year `>= 2023` (`SEED = 20261221`), excluding all 145 unique DOIs from the five prior ESS-DIVE surveys; 16 candidate packages without TROWEL-readable tabular files or `contentUrl` were skipped during drawing and logged in `surveyed_datasets.tsv`.
- **Sampled datasets:** 50 randomly selected datasets, **47 of which supplied extracted variable rows** via `trowel get-essdive-metadata` and `trowel get-essdive-variables` (2,188 compiled data-dictionary rows from 65 data dictionaries, 847 with both definitions and non-NA units; 2,299 extracted variable rows across 208 data files). Three datasets (`#3`, `#46`, `#47`) yielded 0 TROWEL-extracted variable rows.

| # | DOI | Year | Dataset |
| --- | --- | --- | --- |
| 1 | `doi:10.15485/2589425` | 2025 | Maps of growing season gross primary production and net ecosystem exchange for Council Road Mile Marker 71, Seward Peninsula, Alaska, [2017-2023] |
| 2 | `doi:10.15485/2370459` | 2024 | Urban Parameters Maricopa County 100m Grid Spacing |
| 3 | `doi:10.5440/1867026` | 2024 | Vegetation Warming Experiment: Landscape-scale digital camera imagery for vegetation phenology, Utqiagvik (Barrow), Alaska, 2020 |
| 4 | `doi:10.15485/1660962` | 2026 | Location Identifiers, Metadata, and Map for Field Measurements at the East-Taylor Watershed Community Observatory, Colorado, USA (Version 3.3) |
| 5 | `doi:10.15485/3374642` | 2026 | WHONDRS Surface Water Geochemistry and Organic Matter Characterization Data from Streams Distributed across Latin America |
| 6 | `doi:10.15485/2566876` | 2025 | Stream bed topography in 2016 at the Lower Montane site in the East River Watershed, Colorado |
| 7 | `doi:10.15485/3818658` | 2026 | COMPASS-FME Chesapeake Bay Synoptic Sites Monitoring: Porewater Peeper Data 2022-2023 |
| 8 | `doi:10.15485/2588706` | 2025 | Metagenome-assembled genomes from soil samples in control and warming plots in Blodgett Forest, CA (2014-2021) |
| 9 | `doi:10.15485/2371853` | 2024 | Shrub Heights at the Teller 27 and Kougarok 64 Field Sites, Seward Peninsula, Alaska, 2021 |
| 10 | `doi:10.15485/1647040` | 2025 | Groundwater table elevation and temperature from 2015 to 2024 at the Lower Montane site in the East River Watershed, Colorado. |
| 11 | `doi:10.15485/2283171` | 2024 | Data and Scripts Associated with the Manuscript “Yakima River Basin Water Column Respiration is a Minor Component of River Ecosystem Respiration” |
| 12 | `doi:10.15485/3006140` | 2025 | 15-minute Parker River gap-filled tide height and salinity data, PIE LTER, Plum Island Sound, MA (2014–2023), for ELM PFLOTRAN modeling |
| 13 | `doi:10.15485/2513843` | 2025 | Arctic shrub and Eriophorum leaf and root decomposition, northern Alaska, 2017-2018 |
| 14 | `doi:10.15485/3422709` | 2026 | Data and scripts associated with “Drying and rewetting of riverbed sediments results in cold to neutral biogeochemical moments” |
| 15 | `doi:10.15485/3023311` | 2026 | Soil and groundwater environmental sensor data, Wax Lake Delta, Louisiana, March 2023 - March 2024 |
| 16 | `doi:10.25581/spruce.118/2574478` | 2025 | SPRUCE Air 13C and 14C Isotopes, Marcell Experimental Forest, Minnesota, 2016-2025 |
| 17 | `doi:10.15485/2006549` | 2023 | Data and scripts associated with the manuscript evaluating the hydrologic responses of the Pacific Northwest watersheds to wildfires (v2) |
| 18 | `doi:10.25581/ornlsfa.032/2475083` | 2024 | Responses of Drying-rewetting (Transient Soil Moisture) and Steady State Soil Moisture Incubation on Soil Organic Carbon Dynamics in Three US Soils, 2017 |
| 19 | `doi:10.25581/spruce.108/1996813` | 2023 | SPRUCE Vegetation Phenology in Experimental Plots from Phenocam Imagery, 2015-2022 |
| 20 | `doi:10.15485/2283434` | 2023 | Duke Forest FACE (FACTS-I): Plant and Soil Response Data |
| 21 | `doi:10.15485/1668054` | 2026 | Anion Data for the East River Watershed, Colorado (2014-2025) |
| 22 | `doi:10.5440/1996546` | 2024 | iButton and Tinytag snow temperature measurements at Teller 27 and Kougarok 64, Seward Peninsula, Alaska, 2021-2022 |
| 23 | `doi:10.15485/1668055` | 2026 | Cation Data for the East River Watershed, Colorado (2014-2025) |
| 24 | `doi:10.15485/2530743` | 2025 | Ground surface temperature derived Snow Cover Properties, Seward Peninsula, Alaska, 2019-2023 |
| 25 | `doi:10.25581/spruce.117/2377706` | 2024 | SPRUCE Vegetation Phenology in Experimental Plots from Phenocam Imagery, 2015-2023 |
| 26 | `doi:10.5440/2322426` | 2024 | Vegetation Warming Experiment: Environmental conditions, Utqiagvik (Barrow), Alaska, 2019 |
| 27 | `doi:10.15485/1998576` | 2023 | Groundwater and Surface Water Flow (GSFLOW) model files for the East River, Colorado |
| 28 | `doi:10.15485/2587812` | 2025 | COMPASS-FME Terrestrial Ecosystem Manipulation to Probe the Effects of Storm Treatments (TEMPEST) Experiment Tree Inventory |
| 29 | `doi:10.15485/2446720` | 2024 | Root biomass and traits across four lowland Panamanian forests from 0 - 1.2 m soil depths |
| 30 | `doi:10.15485/3377028` | 2026 | Microbial community data from throughfall exclusion experiment: Metadata, SI, community composition, LefSe, and FunGuilR data tables from PARCHED Panama tropical forest soils, 2024-2025 |
| 31 | `doi:10.15485/3024605` | 2026 | SPRUCE Peat Core Sample Collection Metadata, Marcell Experimental Forest, Minnesota, August 2025 |
| 32 | `doi:10.15485/2997759` | 2026 | Blodgett 13C–labeled litter incubation 2016-2019 |
| 33 | `doi:10.15485/3374640` | 2026 | Dated soil C–N–P profiles, water quality, and chamber fluxes across Ohio and Michigan wetlands (2024–2025) |
| 34 | `doi:10.15485/2507189` | 2025 | Shrub Expansion Simulations at Trail Valley Creek Tundra site using E3SM Land Model (ELM) Arctic-focused Version |
| 35 | `doi:10.5440/1696801` | 2024 | Plant Physiology, Alder and Willow Species, Seward Peninsula, Alaska, 2019 |
| 36 | `doi:10.15485/2524058` | 2025 | Redox Potential of Intermittently Wet Soil, Old Woman Creek National Estuarine Research Reserve, Huron, OH, 2023-05-10 to 2023-12-15 |
| 37 | `doi:10.15485/2587101` | 2025 | Metagenome-assembled genomes from topsoils collected during NEON campaign in East River, CO (06/14/2018-06/28/2018) |
| 38 | `doi:10.15485/2563574` | 2025 | Metagenome-assembled genomes from Wind River Basin floodplain sediments Riverton, Wyoming site (May to September 2017) |
| 39 | `doi:10.15485/2997559` | 2025 | Metagenome-assembled genomes from East River floodplain sediments near Crested Butte, CO, USA (May to September 2018) |
| 40 | `doi:10.15485/2589093` | 2026 | Groundwater and river water elevations and temperature from 2017 to 2022 across Meander Z in the East River Watershed, Colorado |
| 41 | `doi:10.15485/2529470` | 2025 | NGEE Arctic Phase 4 Plant Functional Type Framework for Pan-Arctic Vegetation |
| 42 | `doi:10.15485/3409437` | 2026 | Warming amplifies the variability of methane emissions from a coastal wetland, 2025, Maryland. |
| 43 | `doi:10.15485/2466124` | 2024 | Meteorological Conditions and Atmospheric Components Concentration in Urban Sites in Knoxville, USA. 2024 |
| 44 | `doi:10.15485/2513865` | 2025 | Model America - 2022 Arizona Building Energy Simulation Results from ORNL's AutoBEM |
| 45 | `doi:10.25581/ornlsfa.026/1853796` | 2025 | TARP Identifying Critical Thresholds for Acute Response of Plants and Ecosystems to Water Stress at Walker Branch Watershed, 2002-2005 |
| 46 | `doi:10.5440/1975126` | 2024 | Vegetation Warming Experiment: Landscape-scale digital camera imagery for vegetation phenology, Utqiagvik (Barrow), Alaska, 2022 |
| 47 | `doi:10.15485/2530175` | 2026 | NGEE Arctic Integrated Modeling (IM3): Improved snow-vegetation interaction |
| 48 | `doi:10.15485/2455025` | 2024 | Parcel scale land cover and land use for Arizona’s urbanized areas, Flagstaff, Phoenix-Mesa, Tucson, Dec 2023 |
| 49 | `doi:10.15485/2283436` | 2024 | Soil Carbon Dynamics Following Land Use Changes and Conversion to Oil Palm Plantations in Tropical Lowlands Inferred From Radiocarbon |
| 50 | `doi:10.15485/2550570` | 2025 | Data Files for Runoff Evaluation in an Earth System Land Model for Permafrost Regions |

## Existing BERVO coverage

Across the 47 variable-supplying datasets, the vast majority of scientific observables mapped directly to existing BERVO terms — demonstrating strong cumulative coverage from prior ESS-DIVE surveys (PRs #321, #324, #344, #354), TRY alignment, and NVS P07 slices:

- **Genomics & MAG assembly (`#8`, `#37`, `#38`, `#39`):** genome size (`BERVO:0003544`), genome GC content (`BERVO:0003545`), genome assembly completeness (`BERVO:0003551`), genome assembly contamination (`BERVO:0003552`), and genome assembly N50 (`BERVO:0003553`).
- **Plant phenology, physiology, forestry & soil-plant water (`#1`, `#19`, `#20`, `#25`, `#26`, `#28`, `#29`, `#35`, `#41`, `#45`):** green and red chromatic coordinates (`BERVO:0004359`, `BERVO:0004775`), leaf mass per area (`BERVO:0002375`), canopy LAI (`BERVO:0001879`), DBH (`BERVO:0001885`), leaf net photosynthetic rate (`BERVO:0002384`), intercellular CO₂ (`BERVO:0002741`), stomatal and boundary-layer conductance (`BERVO:0002392`, `BERVO:0003523`), transpiration (`BERVO:0002483`), volumetric soil water content (`BERVO:0001743`), and soil matric potential (`BERVO:0003510`).
- **Hydrology, water quality, porewater, FT-ICR-MS & isotopes (`#5`, `#7`, `#10`, `#12`, `#14`, `#15`, `#16`, `#17`, `#21`, `#23`, `#27`, `#33`, `#36`, `#40`, `#50`):** streamflow (`BERVO:0001993`), water table elevation (`BERVO:0002022`), groundwater recharge (`BERVO:0002006`), aridity index (`BERVO:0003549`), drainage basin (`BERVO:8001494`), specific conductance (`BERVO:0002832`), salinity (`BERVO:0002831`), water/soil redox potential (`BERVO:0002830`, `BERVO:0002857`), dissolved ferrous and ferric iron (`BERVO:0002193`, `BERVO:0002845`), dissolved sulfide (`BERVO:0002195`), NPOC (`BERVO:0003390`), total dissolved nitrogen (`BERVO:0002852`), dissolved trace metals (`BERVO:0003376`–`0003389`, `BERVO:0004402`), FT-ICR-MS indices (`BERVO:0003501`–`0003507`, `BERVO:0004364`–`0004369`), fraction modern (`BERVO:0003490`), Δ¹⁴C (`BERVO:0003361`), conventional radiocarbon age (`BERVO:0003491`), and diffusive/ebullitive methane fluxes (`BERVO:0003494`, `BERVO:0003495`).
- **Surface energy balance, snow & land-model outputs (`#22`, `#24`, `#34`, `#42`, `#43`):** GPP, ecosystem/autotrophic/heterotrophic respiration, sensible and latent heat fluxes (`BERVO:0001954`, `BERVO:0001953`), shortwave/longwave radiation, albedo, snow water equivalent (`BERVO:0001873`), soil temperature (`BERVO:0001477`), and ground interface temperature (`BERVO:0004401`).

## New supporting concepts added

Eight supporting concepts (`BERVO:8001563`–`BERVO:8001570`) were added covering ATP biomass biomarkers, soil hydrolysable lipids and their constituent compound classes, fatty acids, dicarboxylic acids, and permafrost zero-curtain periods:

| BERVO term | ID | Parent | Cross-reference |
| --- | --- | --- | --- |
| Adenosine triphosphate | `BERVO:8001563` | Organic compound | `CHEBI:15422` |
| Hydrolysable lipid | `BERVO:8001564` | Lipid |  |
| Fatty acid | `BERVO:8001565` | Lipid | `CHEBI:35366` |
| Dicarboxylic acid | `BERVO:8001566` | Organic compound | `CHEBI:35692` |
| Zero-curtain period | `BERVO:8001567` | Time |  |
| Fatty alcohol | `BERVO:8001568` | Lipid; Hydrolysable lipid | `CHEBI:24026` |
| Omega-hydroxy fatty acid | `BERVO:8001569` | Fatty acid; Hydrolysable lipid | `CHEBI:10615` |
| Mid-chain hydroxy fatty acid | `BERVO:8001570` | Fatty acid; Hydrolysable lipid |  |

## New variables added

Thirty-eight variable terms (`BERVO:0004795`–`BERVO:0004832`) were added across five thematic groups:

### 1. Dissolved trace elements in water (`#23`)

| Survey names | BERVO term | Category | `has_units` |
| --- | --- | --- | --- |
| `antimony` (`#23`) | Dissolved antimony concentration (`BERVO:0004795`) | Water quality variable | `ug.L-1` |
| `beryllium` (`#23`) | Dissolved beryllium concentration (`BERVO:0004796`) | Water quality variable | `ug.L-1` |
| `europium` (`#23`) | Dissolved europium concentration (`BERVO:0004797`) | Water quality variable | `ug.L-1` |
| `germanium` (`#23`) | Dissolved germanium concentration (`BERVO:0004798`) | Water quality variable | `ug.L-1` |
| `rubidium` (`#23`) | Dissolved rubidium concentration (`BERVO:0004799`) | Water quality variable | `ug.L-1` |
| `selenium` (`#23`) | Dissolved selenium concentration (`BERVO:0004800`) | Water quality variable | `ug.L-1` |
| `silver` (`#23`) | Dissolved silver concentration (`BERVO:0004801`) | Water quality variable | `ug.L-1` |
| `thorium` (`#23`) | Dissolved thorium concentration (`BERVO:0004802`) | Water quality variable | `ug.L-1` |
| `tin` (`#23`) | Dissolved tin concentration (`BERVO:0004803`) | Water quality variable | `ug.L-1` |
| `uranium` (`#23`) | Dissolved uranium concentration (`BERVO:0004804`) | Water quality variable | `ug.L-1` |
| `vanadium` (`#23`) | Dissolved vanadium concentration (`BERVO:0004805`) | Water quality variable | `ug.L-1` |

### 2. Aquatic respiration, sediment ATP, and sediment specific surface area (`#11`, `#14`)

| Survey names | BERVO term | Category | `has_units` |
| --- | --- | --- | --- |
| `Corrected_Value` (`#11`) | Water column aerobic respiration rate (`BERVO:0004806`) | Water quality variable | `mg{O2}.L-1.d-1` |
| `ERtot_Areal` (`#11`) | Stream ecosystem respiration rate (`BERVO:0004807`) | Water quality variable | `g{O2}.m-2.d-1` |
| `ERtot_Volumetric` (`#11`) | Volumetric stream ecosystem respiration rate (`BERVO:0004808`) | Water quality variable | `mg{O2}.L-1.d-1` |
| `Median_ATP_picomoles_per_g` (`#14`) | Sediment ATP concentration (`BERVO:0004809`) | Sediment variable | `pmol.g-1` |
| `Mean_Specific_Surface_Area_m2_per_g` (`#14`) | Sediment specific surface area (`BERVO:0004810`) | Sediment variable | `m2.g-1\|m2.kg-1` |

### 3. Wetland C/N/P accumulation and soil hydrolysable lipids (`#32`, `#33`)

| Survey names | BERVO term | Category | `has_units` |
| --- | --- | --- | --- |
| `Carbon Seq Rate` (`#33`) | Soil carbon sequestration rate (`BERVO:0004811`) | Soil biogeochemistry variable | `g{C}.m-2.a-1` |
| `Nitrogen Acc Rate` (`#33`) | Soil nitrogen accumulation rate (`BERVO:0004812`) | Soil biogeochemistry variable | `g{N}.m-2.a-1` |
| `Phosphorus Acc Rate` (`#33`) | Soil phosphorus accumulation rate (`BERVO:0004813`) | Soil biogeochemistry variable | `g{P}.m-2.a-1` |
| `Totalhydrolysablelipids` (`#32`) | Soil hydrolysable lipid concentration (`BERVO:0004814`) | Soil organic matter variable | `ug.g-1{C}\|mg.g-1{C}\|ug.g-1` |
| `TotalFA` (`#32`) | Soil hydrolysable fatty acid concentration (`BERVO:0004815`) | Soil organic matter variable | `ug.g-1{C}\|ug.g-1` |
| `TotalOH` (`#32`) | Soil hydrolysable fatty alcohol concentration (`BERVO:0004816`) | Soil organic matter variable | `ug.g-1{C}\|ug.g-1` |
| `TotalwOHacid` (`#32`) | Soil omega-hydroxy acid concentration (`BERVO:0004817`) | Soil organic matter variable | `ug.g-1{C}\|ug.g-1` |
| `Totaldiacid` (`#32`) | Soil dicarboxylic acid concentration (`BERVO:0004818`) | Soil organic matter variable | `ug.g-1{C}\|ug.g-1` |
| `TotalMidchainacid` (`#32`) | Soil mid-chain hydroxy acid concentration (`BERVO:0004819`) | Soil organic matter variable | `ug.g-1{C}\|ug.g-1` |

### 4. Permafrost zero-curtain and snow cover properties (`#24`)

| Survey names | BERVO term | Category | `has_units` |
| --- | --- | --- | --- |
| `total_zero_curtain`, `fall_ZC`, `spring_ZC` (`#24`) | Zero-curtain duration (`BERVO:0004820`) | Soil heat variable | `d` |
| `fall_ZC_jday` (`#24`) | Fall zero-curtain onset day of year (`BERVO:0004821`) | Soil heat variable | `1` |
| `spring_ZC_jday` (`#24`) | Spring zero-curtain onset day of year (`BERVO:0004822`) | Soil heat variable | `1` |
| `snow2_index`, `snow3_index` (`#24`) | Snow insulation index (`BERVO:0004823`) | Snow variable | `1` |
| `snow_cover` (`#24`) | Snow cover presence (`BERVO:0004824`) | Snow variable | `NA` |

### 5. Plant physiology, tree/shrub growth, hydrology, and metagenomics (`#8`, `#9`, `#12`, `#27`, `#35`, `#45`)

| Survey names | BERVO term | Category | `has_units` |
| --- | --- | --- | --- |
| `BA_Per_Day_mm` (`#45`) | Tree basal area increment rate (`BERVO:0004825`) | Plant trait variable | `mm2.d-1\|cm2.a-1` |
| `Asat` (`#35`) | Light-saturated leaf net photosynthetic rate (`BERVO:0004826`) | Leaf net photosynthetic rate per unit area | `umol{CO2}.m-2.s-1` |
| `Amax` (`#35`) | Light- and CO2-saturated leaf net photosynthetic rate (`BERVO:0004827`) | Leaf net photosynthetic rate per unit area | `umol{CO2}.m-2.s-1` |
| `Shrub_height_m` (`#9`) | Shrub height (`BERVO:0004828`) | Plant height | `m\|cm` |
| `tide_height` (`#12`) | Tide height (`BERVO:0004829`) | Water level | `m` |
| `ETg_mm` (`#27`) | Groundwater evapotranspiration (`BERVO:0004830`) | Evapotranspiration flux | `mm.d-1\|mm.a-1` |
| `QIF_mm` (`#27`) | Hillslope interflow (`BERVO:0004831`) | Hydrology variable | `mm.d-1\|mm.a-1` |
| `sequencing-yield` (`#8`) | Metagenome sequencing yield (`BERVO:0004832`) | Genomic variable | `{bp}` |

## Points to note

- **Cumulative ESS-DIVE tracking (`src/scripts/essdive/surveyed_datasets.tsv`).** All six surveys (195 sampled datasets + 16 skipped candidates = 211 unique DOIs) are now logged in `src/scripts/essdive/surveyed_datasets.tsv` so future surveys can draw cleanly from the remaining eligible pool without regex-scraping Markdown docs or re-probing un-extractable packages.
- **Completing East River ICP-MS dissolved trace metals (`#23`, `BERVO:0004795`–`0004805`).** All 11 remaining dissolved trace elements reported in the East River cation suite (`Sb`, `Be`, `Eu`, `Ge`, `Rb`, `Se`, `Ag`, `Th`, `Sn`, `U`, `V`) now have `Water quality variable` terms (`ug.L-1`) matching `BERVO:0003376`–`0003389` and `BERVO:0004402`.
- **Hydrolysable lipid parts vs. totals (`#32`, `BERVO:0004814`–`0004819`) and PLFA re-parenting.** Following the PLFA pattern from PR #354, the five hydrolysable lipid compound-class concentrations (`TotalFA`, `TotalOH`, `TotalwOHacid`, `Totaldiacid`, `TotalMidchainacid`) link to `Soil hydrolysable lipid concentration` via `part_ofs` rather than `Category`, because each class is a constituent fraction of the total hydrolysable lipid pool. With `Fatty acid` (`BERVO:8001565`, `CHEBI:35366`) added here, pre-existing `Phospholipid fatty acid` (`BERVO:8001553`) was also re-parented from `Lipid` to `Fatty acid`.
- **Pre-existing terms updated (`BERVO:8001553`, `BERVO:0002384`).** With `Fatty acid` (`BERVO:8001565`, `CHEBI:35366`) added here, `Phospholipid fatty acid` (`BERVO:8001553`) was re-parented from `Lipid` to `Fatty acid`. On `Leaf net photosynthetic rate per unit area` (`BERVO:0002384`), the `Comment` was updated to cross-reference `BERVO:0004826` (`Asat`) and disambiguate the TRY/Wright et al. `Amax` convention from light- and CO₂-saturated `Amax` (`BERVO:0004827`).
- **Zero-curtain `measurement_ofs` (`BERVO:0004820`–`0004822`).** `measurement_ofs` is deliberately left empty on the zero-curtain duration and onset day-of-year variables (`BERVO:0004820`–`0004822`) because `Zero-curtain period` (`BERVO:8001567`) is already linked via `contexts`.
- **Unmapped survey columns:** Individual hydrolysable lipid monomer peak columns (`#32`), relative metabolomics peak intensities (`#18`), SHAP/bootstrap ML diagnostics (`#14`), urban building-energy simulation parameters (`#2`, `#44`, `#48` — outside core ecological/biogeochemical scope), CoreMS calibration scores (`#5`), PhenoCam image-count/CI logs (`#19`, `#25`), SESAR/IGSN and JGI/GOLD accession metadata (`#8`, `#31`, `#37`–`#39`), and QA/QC flags (`#7`, `#27`) were left unmapped.
