# Alignment with an ESS-DIVE 40-dataset survey (December 14, 2026)

In December 2026, a fourth random survey of **40 public [ESS-DIVE](https://ess-dive.lbl.gov/) datasets** was run with [TROWEL](https://github.com/bioepic-data/trowel), following the initial 10-dataset survey ([Alignment with an ESS-DIVE survey](essdive-survey-alignment.md)), the 20-dataset survey ([Alignment with an ESS-DIVE survey (Dec 2026)](essdive-survey-2026-12-alignment.md)), and the first 40-dataset survey ([Alignment with an ESS-DIVE 40-dataset survey](essdive-survey-40-alignment.md)).

## Sampling and extraction

- **Catalogue size:** 1,620 public ESS-DIVE packages.
- **Eligible pool:** 575 packages with `dateUploaded` on or after `2023-12-14` and publication year `>= 2023` (`SEED = 20261214`), excluding all 66 unique DOIs from the three prior ESS-DIVE surveys; 11 candidate packages with no TROWEL-readable tabular files were skipped during drawing.
- **Sampled datasets:** 40 randomly selected datasets, **38 of which supplied extracted variable rows** via `trowel get-essdive-metadata` and `trowel get-essdive-variables` (1,509 compiled data-dictionary rows from 58 data dictionaries; 87,821 raw extracted column rows including high-resolution mass-spectrometry feature matrices and 350–2500 nm spectral wavelength bands; 978 rows with both definitions and units). Datasets `#4` (`doi:10.15485/3003420`, PFLOTRAN modeling archive) and `#25` (`doi:10.15485/2453885`, GSFLOW model archive) yielded 0 extracted variable rows.

| # | DOI | Year | Dataset |
| --- | --- | --- | --- |
| 1 | `doi:10.5440/1866618` | 2024 | Vegetation Warming Experiment: Chamber and ambient plot digital camera imagery for vegetation phenology, Utqiagvik (Barrow), Alaska, 2021 |
| 2 | `doi:10.5440/1783191` | 2023 | Full spectrum (350-2500 nm) canopy spectral reflectance, Seward Peninsula, Alaska, 2018 |
| 3 | `doi:10.15485/3024780` | 2026 | TEMPEST3 surface runoff water chemistry and organic matter composition |
| 4 | `doi:10.15485/3003420` | 2025 | Hyporheic-zone Processes and Stream Oxygen Dynamics: Insights from a Multiscale Reactive Transport Model: Modeling Archive |
| 5 | `doi:10.15485/3024130` | 2026 | RC-SFA Data Management Templates and Guidance for Standardized, Reusable AI-Ready Data Packages |
| 6 | `doi:10.15486/NGT/1961178` | 2023 | Tree damage and mortality measurements across seven ForestGEO plots in the tropics between Oct 2016 and Mar 2023 |
| 7 | `doi:10.15485/3016270` | 2026 | Data from Stewart et al. 2026 "Organic Colloid Composition in Variable-Redox Porewaters within a Mountainous Floodplain" |
| 8 | `doi:10.5440/1630996` | 2024 | Vegetation Warming Experiment: Chamber and ambient plot digital camera imagery for vegetation phenology, Utqiagvik (Barrow), Alaska, 2019 |
| 9 | `doi:10.15485/2998439` | 2026 | Porewater chemistry in Typha-dominated brackish tidal marsh, PIE LTER, Plum Island Sound, MA, July 2022–September 2024 |
| 10 | `doi:10.15485/2511314` | 2025 | Observed and Imputed Volumetric Soil Water Content Timeseries for the New Mexico Elevation Gradient |
| 11 | `doi:10.15485/3023310` | 2026 | WHONDRS Surface Water and Sediment Geochemistry and Organic Matter Characterization Data from Streams across HJ Andrews Experimental Forest, Oregon (v2) |
| 12 | `doi:10.15485/2475020` | 2024 | Continuous snow depth, ground interface temperature and shallow soil temperature measurements from 2021-10-1 to 2022-6-14, Seward Peninsula, Alaska |
| 13 | `doi:10.15486/NGT/1995425` | 2024 | Soil Water Percolation Flux, April 2017 to March 2019, BR-Ma2, Manaus |
| 14 | `doi:10.15485/2998468` | 2025 | Machine learning model inputs, outputs, and scripts associated with “Artificial intelligence-guided iterations between observations and modeling significantly improve environmental predictions” |
| 15 | `doi:10.15485/2350835` | 2023 | Association between soil organic carbon and calcium in acidic grassland soils from Point Reyes National Seashore, CA |
| 16 | `doi:10.5440/1886061` | 2024 | Vegetation Warming Experiment: Thaw depth and dGPS locations, Utqiagvik, Alaska, 2021 |
| 17 | `doi:10.5440/2323488` | 2026 | Vegetation Warming Experiment: Plant Physiology, Utqiagvik (Barrow), Alaska, 2018 |
| 18 | `doi:10.5440/1783190` | 2023 | Full Spectrum, 350 - 2500 nm, Leaf and Canopy Spectral Reflectance, Seward Peninsula, Alaska, 2017 |
| 19 | `doi:10.15485/3030079` | 2026 | SPRUCE Wood Anatomy of Picea mariana and Larix laricina in SPRUCE Experimental Plots, Marcell Experimental Forest, Minnesota, July 2023 |
| 20 | `doi:10.15485/3001080` | 2025 | Data for Kim et al., "Variations in the optical and molecular composition of dissolved organic matter exported from coastal wetlands" |
| 21 | `doi:10.15485/3363470` | 2026 | Radiocarbon age at Teller and Kougarok field sites, Seward Peninsula, Alaska |
| 22 | `doi:10.15485/2523682` | 2024 | Rhizosphere Soil Biogeochemical Data and Photosynthetic Data of Vicia Faba in a Rhizobox |
| 23 | `doi:10.15485/2345682` | 2024 | Weather data at The Morton Arboretum 2017-2023 |
| 24 | `doi:10.15485/3376634` | 2026 | In Situ Soil Moisture and Thaw Depth Measurements Coincident with Airborne SAR Data Collections, Seward Peninsula, Alaska, 2022 |
| 25 | `doi:10.15485/2453885` | 2024 | Groundwater and Surface Water Flow (GSFLOW) model files to explore bedrock circulation depth and porosity in Copper Creek, Colorado |
| 26 | `doi:10.15485/2550665` | 2025 | 2019 Meander C and Meander Z floodplain groundwater chemistry from the East River Watershed, CO, USA |
| 27 | `doi:10.15485/2999588` | 2025 | Data from a throughfall exclusion experiment: Fine root dynamics, morphology, chemistry, and AMF colonization across four lowland Panamanian forests |
| 28 | `doi:10.15485/3024076` | 2026 | Soil Characterizations of Five Urban Sites in Knoxville, Tennessee. 2024-2025 |
| 29 | `doi:10.15485/2998779` | 2026 | Data for "Depth of nutrient uptake by deep-rooted plants is regulated by water availability" |
| 30 | `doi:10.15485/3024397` | 2026 | Patch-level CO2 and CH4 fluxes and porewater concentrations in experimental wetlands, 5 and 10 PPT saltwater intrusion simulations, Louisiana 2023-2024 |
| 31 | `doi:10.15486/NGT/1975761` | 2023 | Litterfall and Branchfall Mass Flux in Malaysia Lambir Hills GEM plots (2008-2010) |
| 32 | `doi:10.15485/2428005` | 2024 | Leaf phenology data at The Morton Arboretum Forestry Plots 2019-2023 |
| 33 | `doi:10.15485/2439400` | 2024 | COMPASS-FME Synoptic Sites Level 1 Sensor Data v1-2 |
| 34 | `doi:10.15485/2561510` | 2025 | Hot Droughts and Forest Tree Dynamics in the Amazon - Statistical Models, Scripts, Data, and Outputs |
| 35 | `doi:10.15485/1997524` | 2025 | CO2 and CH4 leaf-level fluxes and soil porewater concentrations from common vegetation patches in Louisiana’s coastal wetlands |
| 36 | `doi:10.15485/3365731` | 2026 | Monthly Mean In Situ Surface Flux Observations Paired with Satellite-Derived and Reanalysis-Based Flux Data for the Great Lakes Region, 2001–2020 |
| 37 | `doi:10.5440/1859756` | 2024 | Vegetation Warming Experiment: Landscape-scale digital camera imagery for vegetation phenology, Utqiagvik, Alaska, 2021 |
| 38 | `doi:10.5440/2368782` | 2024 | LiDAR Point Cloud Data from the 2018 NGEE Arctic UAS Campaign at the Kougarok 64 Field Site, Seward Peninsula, Alaska |
| 39 | `doi:10.25581/spruce.126/2568468` | 2025 | SPRUCE Surface N2O fluxes measured with LI-7820, 2024 |
| 40 | `doi:10.15485/2478860` | 2024 | Temperature, Humidity, and Time-Lapse Video Data from Yosemite National Park, Water Year 2024 |

## Existing BERVO coverage

Across the 38 variable-supplying datasets, the large majority of scientific observables mapped directly to existing BERVO terms — including many terms recently added in the December 9, 2026 40-dataset survey (PR #324) and TRY alignment:

- **Meteorology, snow, radiation & surface fluxes (`#10`, `#12`, `#23`, `#30`, `#35`, `#36`, `#39`, `#40`):** air temperature (`BERVO:0001370`), relative humidity (`BERVO:0001910`), dewpoint temperature (`BERVO:0001912`), VPD (`BERVO:0001913`), atmospheric pressure (`BERVO:0001375`), precipitation (`BERVO:0001342`), sensible and latent heat fluxes (`BERVO:0001954`, `BERVO:0001953`), shortwave and longwave radiation (`BERVO:0001867`, `BERVO:0001380`), snowpack depth (`BERVO:0001572`), methane flux (`BERVO:0002205`), ebullitive and diffusive methane fluxes (`BERVO:0003494`, `BERVO:0003495`), and nitrous oxide flux (`BERVO:0002206`).
- **Soil physics, permafrost, geochemistry & radiocarbon (`#10`, `#12`, `#15`, `#16`, `#21`, `#22`, `#24`, `#28`, `#29`):** soil temperature (`BERVO:0001477`), volumetric and gravimetric water content (`BERVO:0001743`, `BERVO:0001858`), soil matric potential (`BERVO:0003510`), thaw depth (`BERVO:0001861`), soil bulk density (`BERVO:0001535`), soil pH (`BERVO:0000882`), soil redox potential (`BERVO:0002857`), soil microbial biomass carbon and nitrogen (`BERVO:0001899`, `BERVO:0001900`), fraction modern radiocarbon (`BERVO:0003490`), Δ¹⁴C (`BERVO:0003361`), and conventional radiocarbon age (`BERVO:0003491`).
- **Hydrology, water quality, porewater & DOM molecular composition (`#3`, `#7`, `#9`, `#11`, `#13`, `#14`, `#20`, `#26`, `#29`, `#30`):** streamflow (`BERVO:0001993`), water depth (`BERVO:0001995`), stream water velocity (`BERVO:0003515`), water table depth (`BERVO:0002005`), groundwater recharge (`BERVO:0002006`), water temperature (`BERVO:0002312`), water pH (`BERVO:0002645`), specific conductance (`BERVO:0002832`), salinity (`BERVO:0002831`), water redox potential (`BERVO:0002830`), dissolved oxygen concentration and saturation (`BERVO:0002314`, `BERVO:0002110`), total suspended solids (`BERVO:0002093`), NPOC (`BERVO:0003390`), total dissolved nitrogen (`BERVO:0002852`), water total nitrogen (`BERVO:0002854`), dissolved inorganic carbon (`BERVO:0002192`), dissolved ferrous iron (`BERVO:0002193`), dissolved sulfide (`BERVO:0002195`), dissolved CO₂ and CH₄ (`BERVO:0003497`, `BERVO:0002202`), water δ¹⁸O and δ²H (`BERVO:0002223`, `BERVO:0002224`), methane δ¹³C and δ²H (`BERVO:0002207`, `BERVO:0002225`), SUVA₂₅₄ (`BERVO:0002105`), FI (`BERVO:0002108`), HIX (`BERVO:0002109`), BIX (`BERVO:0002203`), spectral slope ratio (`BERVO:0002204`), freshness index (`BERVO:0002213`), NOSC (`BERVO:0003501`), AI and AI_mod (`BERVO:0003502`, `BERVO:0003503`), DBE (`BERVO:0003504`), carbon oxidation Gibbs free energy (`BERVO:0003505`), and O:C and H:C molar ratios (`BERVO:0003506`, `BERVO:0003507`).
- **Plant physiology, wood anatomy & canopy remote sensing (`#2`, `#6`, `#17`, `#18`, `#19`, `#22`, `#29`, `#30`, `#35`):** net photosynthetic rate (`BERVO:0002384`), stomatal conductance (`BERVO:0002392`), leaf boundary layer conductance (`BERVO:0003523`), leaf stomatal ratio (`BERVO:0003524`), leaf temperature (`BERVO:0003521`), leaf-to-air VPD (`BERVO:0003522`), intercellular CO₂ (`BERVO:0002741`), $C_i/C_a$ (`BERVO:0002561`), transpiration (`BERVO:0002483`), wood density (`BERVO:0002371`), DBH (`BERVO:0001885`), tree ring width (`BERVO:0002443`), stem conduit diameter and density (`BERVO:0002409`, `BERVO:0002410`), surface spectral reflectance (`BERVO:0002290`), NDVI (`BERVO:0001969`), PRI (`BERVO:0002307`), and PSRI (`BERVO:0003542`).

## New supporting concepts added

Fifteen supporting concepts (`BERVO:8001536`–`BERVO:8001545`, `BERVO:8001547`–`BERVO:8001551`; `BERVO:8001546` was retired during PR review in favor of existing `Phenological progress` `BERVO:8000011`) were added covering isotopes, trace elements, wood growth-ring zones, growing season, aquatic biota/mats, PARAFAC decomposition, and geochemical ratios:

| BERVO term | ID | Parent | Cross-reference |
| --- | --- | --- | --- |
| Oxygen-17 | `BERVO:8001536` | Isotope | `CHEBI:33819` |
| Strontium-86 | `BERVO:8001537` | Isotope |  |
| Strontium-87 | `BERVO:8001538` | Isotope |  |
| Germanium | `BERVO:8001539` | Element | `CHEBI:30441` |
| Rubidium | `BERVO:8001540` | Element | `CHEBI:33322` |
| Cesium | `BERVO:8001541` | Element | `CHEBI:30514` |
| Europium | `BERVO:8001542` | Element | `CHEBI:32999` |
| Earlywood | `BERVO:8001543` | Wood | `PO:0004515` |
| Latewood | `BERVO:8001544` | Wood | `PO:0004516` |
| Growing season | `BERVO:8001545` | Time |  |
| Aquatic macrophyte | `BERVO:8001547` | Plant |  |
| Algal mat | `BERVO:8001548` | Environmental material |  |
| Parallel factor analysis | `BERVO:8001549` | Method |  |
| Magnesium to strontium ratio | `BERVO:8001550` | Ratio |  |
| Strontium-87 to strontium-86 ratio | `BERVO:8001551` | Ratio |  |

## New variables added

Forty-six variable terms (`BERVO:0004356`–`BERVO:0004401`) were added across four thematic groups:

### 1. Wood anatomy, plant phenology, and leaf gas exchange

| Survey names | BERVO term | Category | `has_units` |
| --- | --- | --- | --- |
| `WT`, `WT_early`, `WT_late` (`#19`) | Wood tracheid cell wall thickness (`BERVO:0004356`) | Plant trait variable | `um` |
| `TSR`, `TSR_early`, `TSR_late` (`#19`) | Wood tracheid thickness-to-span ratio (`BERVO:0004357`) | Plant trait variable | `1` |
| `LF`, `LF_early`, `LF_late` (`#19`) | Wood tracheid lumen fraction (`BERVO:0004358`) | Plant trait variable | `1` |
| `gcc`, `smoothGCC` (`#32`) | Green chromatic coordinate (`BERVO:0004359`) | Spectral vegetation index | `1` |
| `Leaf_SOS_DOY` (`#32`) | Start of growing season day of year (`BERVO:0004360`) | Plant variable | `1` |
| `Leaf_POS_DOY` (`#32`) | Peak of growing season day of year (`BERVO:0004361`) | Plant variable | `1` |
| `Leaf_EOS_DOY` (`#32`) | End of growing season day of year (`BERVO:0004362`) | Plant variable | `1` |
| `flux_leaf_ch4` (`#35`) | Leaf methane flux (`BERVO:0004363`) | Methane flux | `nmol.m-2.s-1\|umol.m-2.s-1` |

### 2. Molecular composition (FT-ICR-MS / CoreMS) and DOM optics

| Survey names | BERVO term | Category | `has_units` |
| --- | --- | --- | --- |
| `DBE_AI` (`#3`, `#11`, `#20`) | Aromaticity index double bond equivalent (`BERVO:0004364`) | Molecular composition variable | `1` |
| `DBE_O` (`#11`) | Oxygen-corrected double bond equivalent (`BERVO:0004365`) | Molecular composition variable | `1` |
| `DBE_C` (`#3`, `#20`) | Carbon-normalized double bond equivalent (`BERVO:0004366`) | Molecular composition variable | `1` |
| `NtoC_ratio` (`#11`) | Organic matter nitrogen to carbon molar ratio (`BERVO:0004367`) | Molecular composition variable | `mol{N}.mol-1{C}` |
| `PtoC_ratio` (`#11`) | Organic matter phosphorus to carbon molar ratio (`BERVO:0004368`) | Molecular composition variable | `mol{P}.mol-1{C}` |
| `NtoP_ratio` (`#11`) | Organic matter nitrogen to phosphorus molar ratio (`BERVO:0004369`) | Molecular composition variable | `mol{N}.mol-1{P}` |
| `kmass.CH2` (`#11`) | Kendrick mass (`BERVO:0004370`) | Molecular composition variable | `u` |
| `kdefect.CH2` (`#11`) | Kendrick mass defect (`BERVO:0004371`) | Molecular composition variable | `u` |
| `lamO2`, `lamO20` (`#11`) | Carbon oxidation thermodynamic efficiency (`BERVO:0004372`) | Molecular composition variable | `1` |
| `delGd`, `delGd0` (`#11`) | Carbon oxidation Gibbs free energy per mole of compound (`BERVO:0004373`) | Molecular composition variable | `kJ.mol-1` |
| `RFE` (`#3`) | Relative fluorescence efficiency (`BERVO:0004374`) | Water quality variable | `1` |
| `comp1_per`–`comp5_per` (`#20`) | Dissolved organic matter PARAFAC component relative abundance (`BERVO:0004375`) | Water quality variable | `1` |

### 3. Water quality, sediment geochemistry, isotopes, and radiocarbon

| Survey names | BERVO term | Category | `has_units` |
| --- | --- | --- | --- |
| `Total_organic_carbon` (`#7`), `TOC` (`#14`) | Water total organic carbon concentration (`BERVO:0004376`) | Water quality variable | `mg{C}.L-1\|umol{C}.L-1` |
| `Total_carbon` (`#7`) | Water total carbon concentration (`BERVO:0004377`) | Water quality variable | `mg{C}.L-1\|umol{C}.L-1` |
| `Inorganic_carbon` (`#7`) | Water total inorganic carbon concentration (`BERVO:0004378`) | Water quality variable | `mg{C}.L-1\|umol{C}.L-1` |
| `poc_mg_l` (`#3`) | Water particulate organic carbon concentration (`BERVO:0004379`) | Water quality variable | `mg{C}.L-1\|umol{C}.L-1` |
| `doc_to_tdn` (`#3`), `doc_tdn` (`#20`) | Dissolved organic carbon to total dissolved nitrogen ratio (`BERVO:0004380`) | Water quality variable | `g{C}.g-1{N}\|mol{C}.mol-1{N}` |
| `poc_to_tn` (`#3`) | Particulate organic carbon to total nitrogen ratio (`BERVO:0004381`) | Water quality variable | `g{C}.g-1{N}\|mol{C}.mol-1{N}` |
| `conc_ul_l_size_cl_1`–`36` (`#3`) | Suspended particle volume concentration (`BERVO:0004382`) | Water quality variable | `uL.L-1` |
| `Normalized_Respiration_Rate_mg_DO_per_H_per_L_sediment`, `Respiration_Rate_mg_DO_per_L_per_H` (`#14`) | Sediment aerobic respiration rate (`BERVO:0004383`) | Sediment variable | `mg{O2}.L-1.h-1` |
| `Extractable_NPOC_mg_per_kg` (`#11`) | Water-extractable organic carbon content (`BERVO:0004384`) | Sediment variable | `mg{C}.kg-1\|g{C}.kg-1` |
| `Extractable_TN_mg_per_kg` (`#11`) | Water-extractable total nitrogen content (`BERVO:0004385`) | Sediment variable | `mg{N}.kg-1\|g{N}.kg-1` |
| `87Sr_86Sr` (`#29`) | Strontium-87 to strontium-86 isotope ratio (`BERVO:0004386`) | Stable isotope variable | `1` |
| `Mg_Sr_molar`, `Calculated_Mg-Sr` (`#29`) | Magnesium to strontium molar ratio (`BERVO:0004387`) | Water quality variable | `mol{Mg}.mol-1{Sr}` |
| `cal_median_BP` (`#21`) | Calibrated radiocarbon age (`BERVO:0004388`) | Radioisotope variable | `a` |

### 4. Hydrology, stream geomorphology, ecology, and climate/meteorology

| Survey names | BERVO term | Category | `has_units` |
| --- | --- | --- | --- |
| `RA_SO` (`#14`) | Stream order (`BERVO:0004389`) | Hydrology variable | `1` |
| `sgr_dk_rav` (`#14`) | Stream channel gradient (`BERVO:0004390`) | Hydrology variable | `m.km-1\|1` |
| `RA_xam2` (`#14`) | Stream cross-sectional area (`BERVO:0004391`) | Hydrology variable | `m2` |
| `dor_pc_pva` (`#14`) | Degree of river regulation (`BERVO:0004392`) | Hydrology variable | `1` |
| `Intermittent_or_Perennial` (`#11`, `#14`) | Streamflow permanence class (`BERVO:0004393`) | Hydrology variable | `NA` |
| `Hydrogeomorphology` (`#11`, `#14`) | Stream channel planform class (`BERVO:0004394`) | Hydrology variable | `NA` |
| `Algal_Mat_Coverage` (`#11`, `#14`) | Benthic algal mat cover class (`BERVO:0004395`) | Ecology variable | `NA` |
| `Macrophyte_Coverage` (`#11`, `#14`) | Aquatic macrophyte cover class (`BERVO:0004396`) | Ecology variable | `NA` |
| `ero_kh_cav`, `ero_kh_uav` (`#14`) | Catchment soil erosion rate (`BERVO:0004397`) | Sediment variable | `kg.har-1.a-1\|t.har-1.a-1` |
| `SPI` (`#29`) | Standardized precipitation index (`BERVO:0004398`) | Climate force variable | `1` |
| `cmi_ix_cyr`, `cmi_ix_uyr` (`#14`) | Climate moisture index (`BERVO:0004399`) | Climate force variable | `1` |
| `SVP` (`#23`) | Saturation vapor pressure (`BERVO:0004400`) | Meteorological variable | `kPa\|Pa` |
| `T*`, `K*` ground interface temperature (`#12`) | Ground interface temperature (`BERVO:0004401`) | Soil heat variable | `Cel\|K` |

## Points to note

- **Wood anatomy disambiguation (`#19`, `BERVO:0004356`–`BERVO:0004358`).** `D`/`D_early`/`D_late` and `TD`/`TD_early`/`TD_late` map directly to existing `Stem conduit diameter` (`BERVO:0002409`, `um`) and `Stem conduit density` (`BERVO:0002410`, `mm-2`), with new `Earlywood` (`BERVO:8001543`, `PO:0004515`) and `Latewood` (`BERVO:8001544`, `PO:0004516`) concepts (both `part_ofs = Wood growth ring`) provided for dataset `contexts` to capture intra-ring zones without minting separate earlywood/latewood variable triples. Three genuinely distinct tracheid metrics are added: single-wall `Wood tracheid cell wall thickness` (`BERVO:0004356`, distinct from double-wall `BERVO:0002678`), Hacke's $(t/b)^2$ `Wood tracheid thickness-to-span ratio` (`BERVO:0004357`, distinct from unsquared xylem-fibre `BERVO:0002668`), and `Wood tracheid lumen fraction` (`BERVO:0004358`, whose denominator is the whole transverse xylem cross-sectional area — distinct from whole-tracheid `BERVO:0003595` which includes cell walls, and from within-cell fibre-specific `BERVO:0002672`).
- **Completing the CoreMS / FT-ICR-MS molecular-composition suite (`#3`, `#11`, `#20`).** Building on `Molecular composition variable` (`BERVO:9000053`, PR #324), this survey adds the remaining standard CoreMS / WHONDRS metrics: `DBE_AI`, `DBE_O`, and `DBE_C` (`BERVO:0004364`–`BERVO:0004366`), the `N:C`, `P:C`, and `N:P` organic-matter molar ratios (`BERVO:0004367`–`BERVO:0004369`), `Kendrick mass` and `Kendrick mass defect` (`BERVO:0004370`–`BERVO:0004371`, UCUM `u`), Song et al.'s `Carbon oxidation thermodynamic efficiency` (`BERVO:0004372`), and compound-normalized `Carbon oxidation Gibbs free energy per mole of compound` (`BERVO:0004373`, `kJ.mol-1`).
- **Freshwater/coastal carbon concentrations and calibrated radiocarbon (`#3`, `#7`, `#14`, `#21`).** Bulk `Water total organic carbon concentration` (`BERVO:0004376`), `Water total carbon concentration` (`BERVO:0004377`), `Water total inorganic carbon concentration` (`BERVO:0004378`, unfiltered TIC distinct from dissolved `BERVO:0002192`), and matrix-general `Water particulate organic carbon concentration` (`BERVO:0004379`, counterpart to seawater-only `BERVO:0003147`) fill key gaps in aquatic carbon reporting, while `Calibrated radiocarbon age` (`BERVO:0004388`) complements `Conventional radiocarbon age` (`BERVO:0003491`).
- **Unmapped survey columns:** PhenoCam camera serial/battery/image-count logs (`#1`, `#8`, `#37`), spectrometer foreoptic/overlap/white-reference settings (`#2`, `#18`), LI-6400XT cuvette/IRGA match diagnostics (`#17`), FT-ICR-MS per-sample peak intensity matrices and CoreMS calibration scores (`#3`, `#11`, `#20`), UAS GNSS/IMU PPK flight telemetry (`#38`), RiverAtlas socioeconomic/ML ensemble diagnostics (`#14`), ESS-DIVE data-management template headers (`#5`), and sample/plot/contact metadata were left unmapped as instrument diagnostics or package bookkeeping.
