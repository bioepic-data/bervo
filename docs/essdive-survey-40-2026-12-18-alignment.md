# Alignment with an ESS-DIVE 40-dataset survey (December 18, 2026)

In December 2026, a fifth random survey of **40 public [ESS-DIVE](https://ess-dive.lbl.gov/) datasets** was run with [TROWEL](https://github.com/bioepic-data/trowel), following the initial survey ([Alignment with an ESS-DIVE survey](essdive-survey-alignment.md)), the 20-dataset survey ([Alignment with an ESS-DIVE survey (Dec 2026)](essdive-survey-2026-12-alignment.md)), the December 9 40-dataset survey ([Alignment with an ESS-DIVE 40-dataset survey](essdive-survey-40-alignment.md)), and the December 14 40-dataset survey ([Alignment with an ESS-DIVE 40-dataset survey (Dec 14 2026)](essdive-survey-40-2026-12-14-alignment.md)).

## Sampling and extraction

- **Catalogue size:** 1,686 public ESS-DIVE packages (queried via DataONE Solr).
- **Eligible pool:** 510 packages with `dateUploaded` on or after `2023-12-18` and publication year `>= 2023` (`SEED = 20261218`), excluding all 105 unique DOIs from the four prior ESS-DIVE surveys; 10 candidate packages were skipped during drawing (9 with no TROWEL-readable tabular files and 1 with a missing `contentUrl` in package metadata).
- **Sampled datasets:** 40 randomly selected datasets, **33 of which supplied extracted variable rows** via `trowel get-essdive-metadata` and `trowel get-essdive-variables` (2,445 compiled data-dictionary rows from 60 data dictionaries, 1,771 with both definitions and non-NA units; 2,267 extracted variable rows across 99 data files). Seven datasets (`#17`, `#23`, `#26`, `#27`, `#30`, `#38`, `#40`) yielded 0 TROWEL-extracted variable rows (e.g., zipped archives, waveform LiDAR, or non-standard tabular layouts).

| # | DOI | Year | Dataset |
| --- | --- | --- | --- |
| 1 | `doi:10.15485/2439768` | 2024 | Vegetation Warming Experiment: Leaf Mass Area, Leaf Carbon and Nitrogen Content, Utqiagvik (Barrow), Alaska, 2018 |
| 2 | `doi:10.5061/DRYAD.0K6DJHB5K` | 2024 | Carbon storage, age, and distribution over time and with hurricane disturbance in Bislay Watershed, Luquillo Experimental Forest, Puerto Rico |
| 3 | `doi:10.15485/2998373` | 2026 | Mountain Basin Controls on the Snow-to-Streamflow Signal: An AIC-Weighted Multiple Linear Regression Framework |
| 4 | `doi:10.15485/17427402` | 2026 | Data from: 'Topography structures tree-growth sensitivity to climate, but not its temporal stability in subalpine conifer forests' |
| 5 | `doi:10.15485/1969564` | 2025 | Multiple RGB ortho-mosaics and digital surface models in 2017 and 2018 across the Lower Montane site in the East River Watershed, Colorado |
| 6 | `doi:10.15485/3818661` | 2026 | COMPASS-FME Chesapeake Bay Synoptic Sites Monitoring: Porewater Sipper Data 2022 |
| 7 | `doi:10.15485/2998327` | 2025 | Specific conductivity and salinity of the Parker River, PIE LTER, Plum Island Sound MA, August-November 2022 |
| 8 | `doi:10.15485/3029573` | 2026 | Data and scripts associated with a manuscript modeling microbial regulation of priming effects |
| 9 | `doi:10.15485/2563565` | 2025 | Metagenome-assembled genomes from Wind River Basin floodplain sediments Riverton, Wyoming site (August 2015) |
| 10 | `doi:10.15485/3818638` | 2026 | COMPASS-FME Chesapeake Bay Synoptic Sites Monitoring: Porewater Rhizon Data 2022-2023 |
| 11 | `doi:10.15486/NGT/2382698` | 2024 | Tropical root traits in response to global changes from 1984 to 2023 |
| 12 | `doi:10.15485/2588875` | 2025 | Metagenome-assembled genomes from Slate River floodplain sediments near Crested Butte, CO, USA (September 2019) |
| 13 | `doi:10.25581/spruce.125/2569521` | 2025 | SPRUCE Vegetation Phenology in Experimental Plots from PhenoCam Imagery, 2015-2024 |
| 14 | `doi:10.15485/2564914` | 2025 | Calcium is associated with specific soil organic carbon decomposition products at Blodgett Forest Research Center, Georgetown, California as analysed with scanning transmission X-ray microscopy carbon near-edge X-ray absorption fine structure spectroscopy |
| 15 | `doi:10.5440/1523635` | 2024 | Vegetation Warming Experiment: Thaw Depth and dGPS locations, Barrow, Alaska, 2017 |
| 16 | `doi:10.15485/3376192` | 2026 | Soil microbiome resilience to short-term (30 days, 90 days) and long-term (1000 days) drought |
| 17 | `doi:10.5440/1170518` | 2025 | Hydraulic Conductivity Measurements, Utqiagvik (Barrow), Alaska, 2014 |
| 18 | `doi:10.5440/1975119` | 2024 | Thaw depth, soil moisture, and vegetation height, Teller and Kougarok sites, Seward Peninsula, Alaska, 2022 |
| 19 | `doi:10.25581/ORNLSFA.031/2274949` | 2024 | Interrelationships among methods of estimating microbial biomass across multiple soil orders and biomes: Supporting data |
| 20 | `doi:10.5440/1960549` | 2023 | Milone eTape Liquid Level Sensor Laboratory Calibration with a Commercial 12.2 cm HS-Flume and 3D Printed 4 cm Micro-HS-Flumes |
| 21 | `doi:10.15485/3001901` | 2026 | SPRUCE Peat Core Sample Collection Metadata, Marcell Experimental Forest, Minnesota, August 2024 |
| 22 | `doi:10.15485/2480291` | 2024 | Experimental Soil Warming Impacts Soil Moisture and Plant Water Stress and Thereby Ecosystem Carbon Dynamics (Blodgett, CA) |
| 23 | `doi:10.15485/2403350` | 2024 | NEON AOP Survey of Upper East River CO Watersheds: Waveform LiDAR Binary Data |
| 24 | `doi:10.25581/SPRUCE.101/1876044` | 2024 | SPRUCE 13C-Phospholipid Fatty Acid (13C-PLFA) Abundances, June 2014-June 2015 |
| 25 | `doi:10.15485/2345681` | 2024 | Dendrometer data at The Morton Arboretum Forestry Plots 2019-2023 |
| 26 | `doi:10.5440/1905096` | 2024 | L0 Data from the 2018 NGEE Arctic LiDAR and Imagery Unoccupied Aerial System Campaign at the Teller 27 Field Site, Seward Peninsula, Alaska |
| 27 | `doi:10.15485/3013567` | 2026 | COMPASS-FME Synoptic Sites Level 2 Sensor Data v2-1 |
| 28 | `doi:10.15485/2341585` | 2024 | Plant physiology, shrub size, thaw depth and soil water content, Seward Peninsula, Alaska, 2023 |
| 29 | `doi:10.15485/3029927` | 2026 | Data for Zheng et al. (2025), "AquaMEND: Reconciling multiple impacts of salinization on soil carbon biogeochemistry" |
| 30 | `doi:10.15485/2335763` | 2024 | Topography and Functional Traits Control the Distribution of Key Shrub Plant Functional Types in Low-Arctic Tundra: Supporting Data |
| 31 | `doi:10.15485/2526684` | 2025 | Porewater and Surface Water Chemistry of Wetland, Old Woman Creek National Estuarine Research Reserve, Huron, OH, 2022-07-06 to 2023-12-15 |
| 32 | `doi:10.15485/2202344` | 2023 | Soil architecture and subsurface stratigraphic heterogeneities across land-lake interfaces along Lake Erie. |
| 33 | `doi:10.15485/2350837` | 2024 | Soil Carbon and Nitrogen Elemental Analysis and Middle Infrared Spectroscopy from the Kougarok Fire Complex, Seward Peninsula, Alaska, 2022 |
| 34 | `doi:10.15485/17432318` | 2026 | Soil Parameters in Three Rural Sites in Knoxville, Tennessee. 2025 |
| 35 | `doi:10.15485/2425965` | 2024 | Volumetric Soil Moisture Measurements at the Teller 27 Site, Seward Peninsula, Alaska, 2022-2023 |
| 36 | `doi:10.15485/3013427` | 2026 | Model Data Archive Associated with Manuscript "Fire-altered Carbon Pools Create Disturbance Memory in Stream Dissolved Organic Carbon" |
| 37 | `doi:10.15485/2583150` | 2025 | COMPASS-FME Synoptic Site Characterization |
| 38 | `doi:10.15485/3028680` | 2026 | Historic climate, cosmogenic 10Be, denudation-rate, and geospatial datasets from the Pikes Peak region, Colorado, USA |
| 39 | `doi:10.15485/2588615` | 2025 | COMPASS-FME Synoptic Site Tree Greenhouse Gas Concentrations |
| 40 | `doi:10.15486/ngt/1958257` | 2024 | Drought index using micrometeorological data from Embrapa weather station at Adolpho Ducke Reserve in Manaus, Brazil |

## Existing BERVO coverage

Across the 33 variable-supplying datasets, the large majority of scientific observables mapped directly to existing BERVO terms — including terms added in prior ESS-DIVE surveys (PRs #321, #324, #344), TRY alignment, and NVS P07 slices:

- **Genomics & MAG assembly (`#9`, `#12`):** genome size (`BERVO:0003544`), genome GC content (`BERVO:0003545`), genome assembly completeness (`BERVO:0003551`), genome assembly contamination (`BERVO:0003552`), and genome assembly N50 (`BERVO:0003553`).
- **Plant traits, phenology, gas exchange & dendrometry (`#1`, `#4`, `#13`, `#18`, `#25`, `#28`):** leaf mass per area (`BERVO:0002375`), leaf carbon and nitrogen content (`BERVO:0002460`, `BERVO:0002461`), green chromatic coordinate (`BERVO:0004359`), tree ring width (`BERVO:0002443`), DBH (`BERVO:0001885`), stem circumference (`BERVO:0002650`), vegetation/canopy height (`BERVO:0001880`), net photosynthetic rate (`BERVO:0002384`), stomatal and boundary-layer conductance (`BERVO:0002392`, `BERVO:0003523`), leaf temperature (`BERVO:0003521`), leaf VPD (`BERVO:0003522`), saturation vapor pressure (`BERVO:0004400`), intercellular CO₂ (`BERVO:0002741`), and transpiration (`BERVO:0002483`).
- **Soil physics, permafrost, geochemistry, radiocarbon & mineralogy (`#2`, `#14`, `#15`, `#18`, `#19`, `#22`, `#28`, `#32`, `#33`, `#34`, `#35`, `#37`):** thaw depth (`BERVO:0001861`), volumetric and gravimetric soil water content (`BERVO:0001743`, `BERVO:0001858`), soil matric potential (`BERVO:0003510`), soil capillary pressure (`BERVO:0001872`), soil temperature (`BERVO:0001477`), soil bulk density (`BERVO:0001535`), soil particle density (`BERVO:0001882`), organic horizon thickness (`BERVO:0002355`), soil pH (`BERVO:0000882`), loss on ignition (`BERVO:0002042`), soil inorganic carbon content (`BERVO:0002864`), soil total sulfur content (`BERVO:0002865`), soil microbial biomass carbon and nitrogen (`BERVO:0001899`, `BERVO:0001900`), fraction modern (`BERVO:0003490`), Δ¹⁴C (`BERVO:0003361`), conventional radiocarbon age (`BERVO:0003491`), number of fires (`BERVO:0002136`), and mineral concepts `Quartz` (`BERVO:8000850`), `Albite` (`BERVO:8000837`), `Kaolinite` (`BERVO:8001400`), `Chlorite group` (`BERVO:8001404`), `Pyrite` (`BERVO:8001408`), `Halite` (`BERVO:8001409`), and `Gypsum` (`BERVO:8000981`).
- **Water quality, porewater, FT-ICR-MS & hydrology (`#3`, `#6`, `#7`, `#10`, `#16`, `#20`, `#29`, `#31`, `#36`):** streamflow (`BERVO:0001993`), snow water equivalent (`BERVO:0001873`), evapotranspiration (`BERVO:0001809`), specific conductance (`BERVO:0002832`), salinity (`BERVO:0002831`), water pH (`BERVO:0002645`), dissolved inorganic carbon (`BERVO:0002192`), dissolved ferrous and ferric iron (`BERVO:0002193`, `BERVO:0002845`), dissolved sulfide (`BERVO:0002195`), sulfate, chloride, bromide, fluoride, ammonium, nitrate, orthophosphate, and FT-ICR-MS metrics `NOSC` (`BERVO:0003501`), `AI_mod` (`BERVO:0003503`), `DBE` (`BERVO:0003504`), `DBE_AI` (`BERVO:0004364`), `DBE_C` (`BERVO:0004366`), and O:C / H:C ratios (`BERVO:0003506`, `BERVO:0003507`).

## New supporting concepts added

Ten supporting concepts (`BERVO:8001553`–`BERVO:8001562`) were added covering phospholipid fatty acids, microbial taxonomic/physiological groups, rock-forming soil minerals, and porous-medium permeability:

| BERVO term | ID | Parent | Cross-reference |
| --- | --- | --- | --- |
| Phospholipid fatty acid | `BERVO:8001553` | Lipid |  |
| Archaea | `BERVO:8001554` | Microbes | `NCBITaxon:2157` |
| Gram-negative bacteria | `BERVO:8001555` | Bacteria |  |
| Gram-positive bacteria | `BERVO:8001556` | Bacteria |  |
| Actinomycetes | `BERVO:8001557` | Gram-positive bacteria |  |
| Anaerobic bacteria | `BERVO:8001558` | Bacteria |  |
| Microcline | `BERVO:8001559` | Alkali feldspar |  |
| Muscovite | `BERVO:8001560` | Mica |  |
| Hornblende | `BERVO:8001561` | Amphibole |  |
| Intrinsic permeability | `BERVO:8001562` | Physical property |  |

## New variables added

Thirty-five variable terms (`BERVO:0004760`–`BERVO:0004794`) were added across four thematic groups:

### 1. Soil microbiology: PLFA biomarkers, PLFA δ¹³C, qPCR gene copies, and microbial DNA

| Survey names | BERVO term | Category | `has_units` |
| --- | --- | --- | --- |
| `PLFA_total` (`#19`), `Total_biomass` (`#24`) | Soil total PLFA concentration (`BERVO:0004760`) | Soil biogeochemistry variable | `nmol.g-1` |
| `PLFA_bacteria` (`#19`) | Soil bacterial PLFA concentration (`BERVO:0004761`) | Soil biogeochemistry variable | `nmol.g-1` |
| `PLFA_fungi` (`#19`), `Fungi_abundance` (`#24`) | Soil fungal PLFA concentration (`BERVO:0004762`) | Soil biogeochemistry variable | `nmol.g-1` |
| `Gram_neg_abundance` (`#24`) | Soil Gram-negative bacterial PLFA concentration (`BERVO:0004763`) | Soil biogeochemistry variable | `nmol.g-1` |
| `Gram_pos_abundance` (`#24`) | Soil Gram-positive bacterial PLFA concentration (`BERVO:0004764`) | Soil biogeochemistry variable | `nmol.g-1` |
| `Actinomycetes_abundance` (`#24`) | Soil actinomycete PLFA concentration (`BERVO:0004765`) | Soil biogeochemistry variable | `nmol.g-1` |
| `Anaerobes_abundance` (`#24`) | Soil anaerobic bacterial PLFA concentration (`BERVO:0004766`) | Soil biogeochemistry variable | `nmol.g-1` |
| `PLFA_fung_bact_ratio` (`#19`) | Soil fungal to bacterial PLFA ratio (`BERVO:0004767`) | Soil biogeochemistry variable | `1` |
| `Total_biomass_d13C` (`#24`) | Soil microbial PLFA delta carbon-13 (`BERVO:0004768`) | Delta carbon-13 | `[ppth]` |
| `Fungi_d13C` (`#24`) | Soil fungal PLFA delta carbon-13 (`BERVO:0004769`) | Soil microbial PLFA delta carbon-13 | `[ppth]` |
| `Bacteria_copy_dry` (`#19`) | Soil bacterial gene copy concentration (`BERVO:0004770`) | Gene copy concentration | `{copies}.g-1` |
| `Fungi_copy_dry` (`#19`) | Soil fungal gene copy concentration (`BERVO:0004771`) | Gene copy concentration | `{copies}.g-1` |
| `Archaea_copy_dry` (`#19`) | Soil archaeal gene copy concentration (`BERVO:0004772`) | Gene copy concentration | `{copies}.g-1` |
| `Fung_bact_copy_ratio` (`#19`) | Soil fungal to bacterial gene copy ratio (`BERVO:0004773`) | Soil biogeochemistry variable | `1` |
| `DNA_yield_dry` (`#19`) | Soil microbial DNA concentration (`BERVO:0004774`) | Soil biogeochemistry variable | `ng.g-1\|ug.g-1` |

### 2. Plant phenology, dendrometry, tree growth, and stem greenhouse gases

| Survey names | BERVO term | Category | `has_units` |
| --- | --- | --- | --- |
| `rcc_mean`, `midday_rcc`, `smooth_rcc_mean` (`#13`) | Red chromatic coordinate (`BERVO:0004775`) | Spectral vegetation index | `1` |
| `APL*` RWI (`#4`) | Tree ring-width index (`BERVO:0004776`) | Plant trait variable | `1` |
| `radial_increment_corr_um`, `radial_increment_uncorr_um` (`#25`) | Stem radial growth increment (`BERVO:0004777`) | Plant trait variable | `um\|mm` |
| `increment_mm` (`#25`) | Stem circumference growth increment (`BERVO:0004778`) | Plant trait variable | `mm\|cm` |
| `CanopyDiameter_cm` (`#28`) | Shrub canopy diameter (`BERVO:0004779`) | Canopy variable | `cm\|m` |
| `CH4_ppm` (`#39`) | Stem methane concentration (`BERVO:0004780`) | Plant trait variable | `umol.mol-1\|[ppm]` |
| `CO2_ppm` (`#39`) | Stem carbon dioxide concentration (`BERVO:0004781`) | Plant trait variable | `umol.mol-1\|[ppm]` |

### 3. Hydrology, snow-to-streamflow, and porous-medium flow

| Survey names | BERVO term | Category | `has_units` |
| --- | --- | --- | --- |
| `pSWE` (`#3`) | Peak snow water equivalent (`BERVO:0004782`) | Snow water equivalent | `mm\|kg.m-2` |
| `SDD` (`#3`) | Snow disappearance day of year (`BERVO:0004783`) | Snow variable | `1` |
| `Q/P` (`#3`) | Catchment runoff ratio (`BERVO:0004784`) | Hydrology variable | `1` |
| `ETP` (`#3`) | Catchment evaporative index (`BERVO:0004785`) | Hydrology variable | `1` |
| `Q7dm` (`#3`) | Seven-day minimum streamflow (`BERVO:0004786`) | Streamflow | `m3.s-1` |
| `fdry` (`#3`) | Dry stream network fraction (`BERVO:0004787`) | Hydrology variable | `1` |
| `LFD` (`#3`) | Low-flow duration (`BERVO:0004788`) | Hydrology variable | `d` |
| `dgwSmm` (`#3`) | Groundwater storage change (`BERVO:0004789`) | Hydrology variable | `mm\|m` |
| `darcy_velocity` (`#36`) | Porous medium Darcy velocity (`BERVO:0004790`) | Soil and water variable | `m.s-1` |
| `permeability` (`#36`) | Porous medium intrinsic permeability (`BERVO:0004791`) | Soil and water variable | `m2` |

### 4. Soil geochemistry and mineralogy

| Survey names | BERVO term | Category | `has_units` |
| --- | --- | --- | --- |
| `mehlichp_ugg` (`#37`) | Mehlich-extractable soil phosphorus content (`BERVO:0004792`) | Soil biogeochemistry variable | `mg{P}.kg-1\|ug{P}.g-1` |
| `Fe_ugg` (`#37`) | Hydrochloric acid-extractable soil iron content (`BERVO:0004793`) | Soil biogeochemistry variable | `mg{Fe}.kg-1\|ug{Fe}.g-1` |
| `Crystallinity` (`#37`) | Soil mineral crystallinity index (`BERVO:0004794`) | Soil variable | `1` |

## Points to note

- **PLFA parts vs. kinds (`#19`, `#24`, `BERVO:0004760`–`BERVO:0004766`).** Taxon-specific PLFA concentrations (`Soil bacterial PLFA concentration`, `Soil fungal PLFA concentration`, Gram-negative/Gram-positive/anaerobic/actinomycete concentrations) are modelled as `part_ofs` their enclosing total rather than subclasses of `Soil total PLFA concentration`, because a group's biomarker sum is a part of the total pool rather than a kind of total. Individual fatty-acid peak columns (`PLFA_8_0` through `PLFA_23_0` in `#24`) were left unmapped as compound-specific chromatographic peaks.
- **PhenoCam chromatic coordinates (`#13`, `BERVO:0004775`).** Adding `Red chromatic coordinate` (`RCC`) completes the standard PhenoCam chromatic-coordinate pair alongside `Green chromatic coordinate` (`BERVO:0004359`, PR #344).
- **Hydrology & ATS reactive-transport terms (`#3`, `#36`, `BERVO:0004782`–`BERVO:0004791`).** Catchment water-balance ratios (`Catchment runoff ratio`, `Catchment evaporative index`), low-flow metrics (`Seven-day minimum streamflow`, `Dry stream network fraction`, `Low-flow duration`), snow-season milestones (`Peak snow water equivalent`, `Snow disappearance day of year`), and core porous-medium transport variables (`Porous medium Darcy velocity`, `Porous medium intrinsic permeability`, distinct from dimensionless `Soil relative permeability` `BERVO:0001871`) fill recurring gaps across both observational basin syntheses and ATS/PFLOTRAN model archives.
- **Unmapped survey columns:** Individual PLFA fatty-acid peak columns (`#24`), AIC/MLR model-selection diagnostics (`#3`, `#4`), PhenoCam camera filenames/image-count/CI-width logs (`#13`), LI-6800 cuvette leak/fan/IRGA diagnostics (`#28`), eTape sensor calibration resistance logs (`#20`), SESAR/IGSN sample registration and JGI/NCBI/GOLD metagenome accession metadata (`#9`, `#12`, `#21`), and QA/QC flags (`#6`, `#10`, `#39`) were left unmapped as instrument diagnostics or package bookkeeping.
