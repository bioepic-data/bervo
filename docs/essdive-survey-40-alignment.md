# Alignment with an ESS-DIVE 40-dataset survey (December 2026)

In December 2026, a third random survey of **40 public [ESS-DIVE](https://ess-dive.lbl.gov/) datasets** was run with [TROWEL](https://github.com/bioepic-data/trowel) at 2× the scale of the 20-dataset survey ([Alignment with an ESS-DIVE survey (Dec 2026)](essdive-survey-2026-12-alignment.md)) and 4× the scale of the initial 10-dataset survey ([Alignment with an ESS-DIVE survey](essdive-survey-alignment.md)).

## Sampling and extraction

- **Catalogue size:** 1,606 public ESS-DIVE packages.
- **Eligible pool:** 597 packages with `dateUploaded` on or after `2023-12-09` and publication year `>= 2023` (`SEED = 20261209`), excluding all 30 DOIs from the October 2026 (10-dataset) and December 7, 2026 (20-dataset) surveys; 12 candidate packages with no TROWEL-readable tabular/XML files were skipped during drawing.
- **Sampled datasets:** 40 randomly selected datasets, **39 of which supplied extracted variable rows** via `trowel get-essdive-metadata` and `trowel get-essdive-variables` (1,582 compiled data-dictionary rows; 1,963 unique extracted variable-name rows, 1,337 with definitions and units). Dataset `#15` (`doi:10.5440/1783193`) exposed only a top-level FLMD manifest alongside a `.zip` archive of spectral files, yielding 0 extracted column names.

| # | DOI | Year | Dataset |
| --- | --- | --- | --- |
| 1 | `doi:10.15485/2425968` | 2024 | Radiocarbon of soil CO2 efflux and soils with experimental soil warming and drying in lowland tropical forests in Panama |
| 2 | `doi:10.15485/2457125` | 2024 | Model code and data: biomass allocation adjustments induced by elevated CO2 and warming in a C3 brackish marsh, 2017-2022, Maryland |
| 3 | `doi:10.15485/3000798` | 2025 | Meteorological Conditions in Urban Sites in Knoxville, USA. 2023 |
| 4 | `doi:10.5440/1170517` | 2025 | CT Scans of Cores Metadata, Utqiagvik (Barrow), Alaska, 2015 |
| 5 | `doi:10.15485/2998331` | 2025 | Upland tidal brackish marsh specific conductivity and salinity measurements, PIE LTER, Plum Island Sound, MA, May-December 2022 |
| 6 | `doi:10.15485/2382720` | 2024 | UAS remote sensing (AltaX platform): Red-green-blue (RGB) imagery, thermal infrared (TIR) imagery, and canopy reflectance (Level 0 data), Seward Peninsula, Alaska, 2022 |
| 7 | `doi:10.15485/3004241` | 2025 | Meteorological Variables and Energy Fluxes at the Pumphouse Site, Crested Butte, CO 2017-2019 |
| 8 | `doi:10.15485/3013901` | 2026 | A network of soil moisture, soil temperature, air temperature, net radiation, ground heat flux and ground water for Chicago, Illinois |
| 9 | `doi:10.15485/2438343` | 2024 | Organic layer thickness and carbon concentration in burned and unburned sites, Seward Peninsula, AK, 2022 |
| 10 | `doi:10.15485/3018020` | 2026 | Post-fire time series of sensor and geochemistry sample data from surface water, groundwater, precipitation, soil, and vegetation across Oak Creek watershed, Washington |
| 11 | `doi:10.25581/spruce.106/1961626` | 2023 | SPRUCE Sphagnum Growth and Photosynthesis Responses to Shading Treatments, 2021 |
| 12 | `doi:10.15485/17430333` | 2026 | Forest Regeneration Mycorrhizal Burnscar Study, San Bernardino Forest Fieldsite Coordinates, California Summer 2026 |
| 13 | `doi:10.15485/3362464` | 2026 | Tussock tundra surface temperatures, ambient air and incoming photosynthetically active radiation measured at the NGEE Arctic Council site, 2021 - 2023 |
| 14 | `doi:10.15485/2998886` | 2026 | Data for Rod et al., "Alternating salt and freshwater floods of coastal soils impact soil structure, hydraulic properties, and oxygen dynamics" |
| 15 | `doi:10.5440/1783193` | 2023 | Full spectrum (350-2500 nm) leaf and canopy spectral reflectance, Seward Peninsula, Alaska, 2019 |
| 16 | `doi:10.15485/2997557` | 2025 | Metagenome-assembled genomes from East River floodplain sediments near Crested Butte, CO, USA (June to September 2017) |
| 17 | `doi:10.15485/2500238` | 2025 | Gap-filled methane and carbon dioxide fluxes across two ecosystem states at the US-OWC AmeriFlux site (2015−2016, 2020−2022) |
| 18 | `doi:10.15485/3006141` | 2025 | Hourly gap-filled meteorological data from PIE LTER measurements (2004-2023) used as drivers to run ELM PFLOTRAN simulations |
| 19 | `doi:10.15486/ngt/1898906` | 2024 | Harmonized wood density data for Central Amazon species in the BIONTE experimental area in Manaus, Brazil |
| 20 | `doi:10.15485/3377026` | 2026 | Post-fire soil respiration in late growing season (2023 and 2024), Kougarok Fire Complex, Seward Peninsula, Alaska |
| 21 | `doi:10.15486/NGT/2229138` | 2024 | Canopy reflectance spectroscopy, thermal images and digital photographs, San Lorenzo, Panama, 2020 |
| 22 | `doi:10.5440/1987841` | 2023 | Co-located temperature and electrical resistivity measurements for permafrost mapping, Teller 27, Teller 47 and Kougarok 64, Seward Peninsula, Alaska, late summers of 2018, 2019, 2021, and 2022 |
| 23 | `doi:10.15485/2587854` | 2025 | Data for Roebuck et al. (2025), "Differences in dissolved organic matter composition between rivers and estuaries is conserved across freshwater and saltwater coastal regions" |
| 24 | `doi:10.15485/2336865` | 2024 | Data and scripts associated with a manuscript on residence time distribution simulation in two 10-kilometer long river sections |
| 25 | `doi:10.15485/2332922` | 2024 | Photosynthetic and stomatal response, and leaf traits, of two pine species, Talladega National Forest, Alabama, 2023 |
| 26 | `doi:10.15485/2473722` | 2024 | Patch-level CO2 and CH4 fluxes and porewater concentrations in experimental wetlands, 2 PPT saltwater intrusion simulations, Aug-Oct 2022: Louisiana |
| 27 | `doi:10.15485/2568416` | 2025 | Processed Soil Respiration at the TRACE experimental Warming project, Aug 2015 - Sep 2017, Sabana, Luquillo, Puerto Rico |
| 28 | `doi:10.15485/2588874` | 2025 | Metagenome-assembled genomes from Slate River floodplain sediments near Crested Butte, CO, USA (June to October 2020) |
| 29 | `doi:10.15485/2405147` | 2024 | The importance of accounting for landscape position when investigating grasslands: A multidisciplinary characterisation of a Californian coastal grassland |
| 30 | `doi:10.15485/2367553` | 2024 | Data and scripts associated with the manuscript "Organic Molecules are Deterministically Assembled in River Sediments" |
| 31 | `doi:10.15485/1779721` | 2026 | Stream discharge and temperature data collected within the East and Taylor Watershed, Colorado for the Lawrence Berkeley National Laboratory Watershed Function Science Focus Area (water years 2019 to 2025) |
| 32 | `doi:10.15485/3364094` | 2026 | Electromagnetic Induction (EMI) Data, 2024, Trail Creek, Colorado |
| 33 | `doi:10.15485/2367554` | 2024 | Subsidence Measurements at the Teller 27 Field Site, Seward Peninsula, Alaska, 2021 |
| 34 | `doi:10.15485/2290364` | 2024 | Modeled estimates of permafrost hydrology and related fields for pan-Arctic region over the period 1980-2100 |
| 35 | `doi:10.5440/2350811` | 2024 | LiDAR Point Cloud Data from the NGEE Arctic UAS Campaigns at the Teller 27 Field Site from 2017 and 2018, Seward Peninsula, Alaska |
| 36 | `doi:10.15485/2335384` | 2024 | Hestia SW-IFL Onroad Fossil Fuel Carbon Dioxide (FFCO2) product: Road segment-level annual FFCO2 emissions across Arizona (2017-2022), version 1.1 |
| 37 | `doi:10.15485/2513897` | 2025 | Data for Photosynthetic responses to temperature across the tropics: a meta-analytic approach |
| 38 | `doi:10.15485/1647654` | 2023 | Sapflow and xylem water isotopes from Snodgrass Mountain, East River Watershed, Colorado USA |
| 39 | `doi:10.15485/3018646` | 2026 | SPRUCE Whole Ecosystem Warming (WEW) Environmental Data and Water Table Summaries, Marcell Experimental Forest, Minnesota, 2015-2024 |
| 40 | `doi:10.15485/2476543` | 2024 | Data from "A Bayesian Record Linkage Approach to Applications in Tree Demography Using Overlapping LiDAR Scans" |

## Existing BERVO coverage

Across the 39 variable-supplying datasets, the majority of scientific observables mapped directly to existing BERVO terms after reducing treatment, replicate, depth, sensor-channel, and gap-filling suffixes:

- **Meteorology, radiation & eddy covariance (`#3`, `#6`, `#7`, `#8`, `#13`, `#17`, `#18`, `#37`, `#39`):** air temperature (`BERVO:0001370`), relative humidity (`BERVO:0001910`), VPD (`BERVO:0001913`), atmospheric pressure (`BERVO:0001375`), wind speed (`BERVO:0001372`), incoming/outgoing/net shortwave and longwave radiation (`BERVO:0001867`, `BERVO:0001938`, `BERVO:0001380`, `BERVO:0001936`, `BERVO:0001932`), PPFD (`BERVO:0001927`), sensible and latent heat fluxes (`BERVO:0001954`, `BERVO:0001953`), ground heat flux (`BERVO:0001952`), evapotranspiration (`BERVO:0001947`), NEE (`BERVO:0002258`), GPP (`BERVO:0001962`), ecosystem respiration (`BERVO:0001963`), methane flux (`BERVO:0002205`), mean annual air temperature (`BERVO:0001417`), and mean annual precipitation (`BERVO:0001897`).
- **Soil physics, permafrost, geochemistry & fire (`#1`, `#4`, `#9`, `#12`, `#14`, `#20`, `#22`, `#27`, `#29`, `#30`, `#39`):** soil temperature (`BERVO:0001477`), volumetric and gravimetric water content (`BERVO:0001743`, `BERVO:0001858`), bulk/apparent electrical conductivity (`BERVO:0002036`), soil apparent dielectric permittivity (`BERVO:0003370`), active layer and thaw depth (`BERVO:0001522`, `BERVO:0001861`), permafrost layer thickness (`BERVO:0003043`), organic horizon thickness (`BERVO:0002355`), soil bulk density (`BERVO:0001535`), SOC and fraction C (`BERVO:0001523`, `BERVO:0003365`–`BERVO:0003367`), soil total C and N stocks (`BERVO:0003024`, `BERVO:0002357`), soil pH in salt solution (`BERVO:0002353`), exchangeable cations and CEC (`BERVO:0002858`–`BERVO:0002862`, `BERVO:0000883`, `BERVO:0002162`), base saturation (`BERVO:0002025`), ESP (`BERVO:0002165`), SAR (`BERVO:0002035`), soil respiration (`BERVO:0001965`), Δ¹⁴C (`BERVO:0003361`), SOC δ¹³C (`BERVO:0003364`), burned area (`BERVO:0002120`), burn status (`BERVO:0002134`), number of fires (`BERVO:0002136`), and year of last fire (`BERVO:0003396`).
- **Hydrology, water quality & CDOM optics (`#2`, `#5`, `#8`, `#10`, `#14`, `#23`, `#24`, `#26`, `#29`, `#31`, `#38`, `#39`):** streamflow (`BERVO:0001993`), water level and gage height (`BERVO:0001997`, `BERVO:0001998`), stream width and depth (`BERVO:0003393`, `BERVO:0003394`), water table depth and elevation (`BERVO:0002005`, `BERVO:0002022`), water temperature (`BERVO:0002312`), salinity (`BERVO:0002831`), specific conductance (`BERVO:0002832`), water pH (`BERVO:0002645`), alkalinity (`BERVO:0002057`, `BERVO:0003129`), DIC (`BERVO:0002192`, `BERVO:0003128`), NPOC (`BERVO:0003390`), total dissolved nitrogen (`BERVO:0002852`), dissolved NH₄⁺ (`BERVO:0002198`), dissolved O₂ (`BERVO:0002314`), dissolved CH₄ (`BERVO:0002202`), water δ¹⁸O and δ²H (`BERVO:0002223`, `BERVO:0002224`), SUVA₂₅₄/SUVA₂₈₀ (`BERVO:0002104`–`BERVO:0002106`), DOM fluorescence (`BERVO:0002107`), FI (`BERVO:0002108`), HIX (`BERVO:0002109`), BIX (`BERVO:0002203`), spectral slope ratio (`BERVO:0002204`), and freshness index (`BERVO:0002213`).
- **Plant physiology, traits & canopy remote sensing (`#11`, `#19`, `#21`, `#25`, `#26`, `#37`, `#38`, `#40`):** LMA (`BERVO:0002185`), leaf area (`BERVO:0002368`), foliar C and N per area and dry mass (`BERVO:0002186`–`BERVO:0002189`), net and gross photosynthetic rate (`BERVO:0002384`, `BERVO:0002595`), $V_{\text{cmax}}$ and $J_{\text{max}}$ (`BERVO:0002388`, `BERVO:0002390`) plus their temperature sensitivities $E_a$ (`BERVO:0002590`, `BERVO:0002591`), TPU (`BERVO:0002594`), dark and light respiration (`BERVO:0002386`, `BERVO:0002556`), stomatal and mesophyll conductance (`BERVO:0002392`, `BERVO:0002560`), transpiration (`BERVO:0002483`), $C_i$ and $C_i/C_a$ (`BERVO:0002741`, `BERVO:0002561`), light compensation and saturation points (`BERVO:0002554`, `BERVO:0002555`), quantum yield (`BERVO:0002597`), NPQ (`BERVO:0002599`), wood density (`BERVO:0002371`), whole-tree sap flow (`BERVO:0001951`), DBH (`BERVO:0001885`), plant and canopy height (`BERVO:0002365`, `BERVO:0001967`), crown projected area and volume (`BERVO:0002695`, `BERVO:0002696`), NDVI (`BERVO:0001969`), and PRI (`BERVO:0002307`), while existing COMO genomic quality concepts (`Genome completeness` `BERVO:8000484`, `Genome contamination` `BERVO:8000485`, `Genome N50` `BERVO:8000486`) were reused as `attributes` on the new MAG quality variables (`#16`, `#28`).

## New supporting concepts and grouping classes added

Thirty-one supporting concepts (`BERVO:8001478`–`BERVO:8001508`) and two grouping classes (`BERVO:9000053`–`BERVO:9000054`) were added across isotopes, stoichiometric ratios, physical properties, processes, plant parts, genomic entities, soil/wetland/fluvial features, anthropogenic sources, ten analytical/sensing methods, and grouping classes for molecular composition and genomic variables:

| BERVO term | ID | Parent | Cross-reference |
| --- | --- | --- | --- |
| Sulfur-33 | `BERVO:8001478` | Isotope | `CHEBI:37980` |
| Oxygen to carbon ratio | `BERVO:8001479` | Ratio |  |
| Hydrogen to carbon ratio | `BERVO:8001480` | Ratio |  |
| Specific surface area | `BERVO:8001481` | Physical property |  |
| Ebullition | `BERVO:8001482` | Process |  |
| Diffusion | `BERVO:8001483` | Process |  |
| Photosynthesis | `BERVO:8001484` | Biological process | `GO:0015979` |
| Leaf fascicle | `BERVO:8001485` | Plant part |  |
| Metagenome | `BERVO:8001486` | Concept |  |
| Metagenome-assembled genome | `BERVO:8001487` | Genome |  |
| Organic soil horizon | `BERVO:8001488` | Soil horizon | `ENVO:03600018` |
| Peat | `BERVO:8001489` | Environmental material |  |
| Peatland | `BERVO:8001490` | Wetland | `ENVO:00000044` |
| Hummock | `BERVO:8001491` | Landform | `ENVO:00000516` |
| Peatland hollow | `BERVO:8001492` | Landform |  |
| Floodplain | `BERVO:8001493` | Landform | `ENVO:00000255` |
| Drainage basin | `BERVO:8001494` | Environmental feature | `ENVO:00000291` |
| Fossil fuel | `BERVO:8001495` | Fuel | `CHEBI:35230` |
| Road | `BERVO:8001496` | Human construction | `ENVO:00000064` |
| Accelerator mass spectrometry | `BERVO:8001497` | Method | `CHMO:0000471` |
| Isotope-ratio mass spectrometry | `BERVO:8001498` | Method | `CHMO:0000506` |
| Fourier transform ion cyclotron resonance mass spectrometry | `BERVO:8001499` | Method | `CHMO:0000502` |
| Electrospray ionization | `BERVO:8001500` | Method | `CHMO:0001659` |
| X-ray computed tomography | `BERVO:8001501` | Method |  |
| Eddy covariance | `BERVO:8001502` | Method |  |
| Distributed temperature sensing | `BERVO:8001503` | Method |  |
| Electromagnetic induction | `BERVO:8001504` | Method |  |
| Light detection and ranging | `BERVO:8001505` | Method |  |
| Shotgun metagenomic sequencing | `BERVO:8001506` | Method |  |
| Oxidation state | `BERVO:8001507` | Physical property |  |
| Dimensionless index | `BERVO:8001508` | Physical property |  |
| Molecular composition variable | `BERVO:9000053` | Variable |  |
| Genomic variable | `BERVO:9000054` | Variable |  |

## New variables added

Sixty-four variable terms (`BERVO:0003490`–`BERVO:0003553`) were added across five thematic groups:

### 1. Radiocarbon, soil respiration partitioning, methane pathways, and fossil fuel emissions

| Survey names | BERVO term | Category | `has_units` |
| --- | --- | --- | --- |
| `f 14c`, `f14c` (`#1`) | Fraction modern radiocarbon (`BERVO:0003490`) | Radioisotope variable | `1` |
| `radiocarbon conventional age ybp` (`#1`) | Conventional radiocarbon age (`BERVO:0003491`) | Radioisotope variable | `a` |
| `f hetero` (`#1`) | Heterotrophic fraction of soil respiration (`BERVO:0003492`) | Soil biogeochemistry variable | `1` |
| `f root` (`#1`) | Autotrophic fraction of soil respiration (`BERVO:0003493`) | Soil biogeochemistry variable | `1` |
| `flux-eb ch4` (`#26`) | Ebullitive methane flux (`BERVO:0003494`) | Methane flux | `nmol.m-2.s-1\|umol.m-2.s-1` |
| `flux-diff ch4` (`#26`) | Diffusive methane flux (`BERVO:0003495`) | Methane flux | `nmol.m-2.s-1\|umol.m-2.s-1` |
| `ffco2tc2017`–`ffco2tc2022` (`#36`) | Fossil fuel carbon dioxide carbon mass emission rate (`BERVO:0003496`) | Biogeochemical flux variable | `t{C}.a-1\|kg{C}.s-1` |

### 2. Dissolved CO₂, CDOM optical indices, and organic matter molecular stoichiometry

| Survey names | BERVO term | Category | `has_units` |
| --- | --- | --- | --- |
| `co2 5`, `co2 10`, `co2 20` (`#26`) | Dissolved carbon dioxide concentration (`BERVO:0003497`) | Water quality variable | `umol.L-1` |
| `s275 295`, `s350 400` (`#23`) | Colored dissolved organic matter spectral slope (`BERVO:0003498`) | Water quality variable | `nm-1` |
| `e2toe3` (`#23`) | Colored dissolved organic matter E2 to E3 ratio (`BERVO:0003499`) | Water quality variable | `1` |
| `fdom rsu per unitdoc`, `a`–`t rsu per unitdoc` (`#23`) | Carbon-normalized dissolved organic matter fluorescence (`BERVO:0003500`) | Water quality variable | `{RSU}.L.mg-1{C}` |
| `nosc` (`#10`, `#30`) | Nominal oxidation state of carbon (`BERVO:0003501`) | Molecular composition variable | `1` |
| `ai` (`#10`, `#30`) | Aromaticity index (`BERVO:0003502`) | Molecular composition variable | `1` |
| `ai mod` (`#10`, `#30`) | Modified aromaticity index (`BERVO:0003503`) | Molecular composition variable | `1` |
| `dbe`, `dbe 1` (`#10`, `#30`) | Double bond equivalent (`BERVO:0003504`) | Molecular composition variable | `1` |
| `gfe`, `delgcox0percmol`, `delgcoxpercmol` (`#10`, `#30`) | Carbon oxidation Gibbs free energy (`BERVO:0003505`) | Molecular composition variable | `kJ.mol-1{C}` |
| `otoc ratio` (`#10`, `#30`) | Organic matter oxygen to carbon molar ratio (`BERVO:0003506`) | Molecular composition variable | `mol{O}.mol-1{C}` |
| `htoc ratio` (`#10`, `#30`) | Organic matter hydrogen to carbon molar ratio (`BERVO:0003507`) | Molecular composition variable | `mol{H}.mol-1{C}` |

### 3. Soil physics, subsurface geophysics, permafrost, and hydrology

| Survey names | BERVO term | Category | `has_units` |
| --- | --- | --- | --- |
| `ssa m2 g` (`#14`) | Soil specific surface area (`BERVO:0003508`) | Soil variable | `m2.g-1\|m2.kg-1` |
| `*_data_k`, `*_fit_k` (`#14`) | Soil unsaturated hydraulic conductivity (`BERVO:0003509`) | Soil and water variable | `cm.d-1\|mm.h-1\|m.s-1` |
| retention-curve matric potential (`#14`) | Soil matric potential (`BERVO:0003510`) | Soil and water variable | `kPa\|MPa` |
| `*_data_pf`, `*_fit_pf` (`#14`) | Soil water pF (`BERVO:0003511`) | Soil and water variable | `1` |
| `dt` (`#22`) | Soil temperature gradient (`BERVO:0003512`) | Soil heat variable | `K.m-1` |
| `res`, `res0-1`–`res5-10` (`#22`); `res 0.25`–`res 5`, `res inf` (`#32`) | Subsurface electrical resistivity (`BERVO:0003513`) | Geology variable | `Ohm.m` |
| `inph.1`–`inph.6` (`#32`) | Subsurface electromagnetic in-phase ratio (`BERVO:0003514`) | Geology variable | `[ppth]` |
| `velocity`, `inlet`/`outlet velocity meter per second` (`#24`) | Stream water velocity (`BERVO:0003515`) | Hydrology variable | `m.s-1` |
| `diff press` (`#31`) | Water gauge pressure (`BERVO:0003516`) | Hydrology variable | `kPa\|Pa` |
| `abs press` (`#31`) | Total water pressure (`BERVO:0003517`) | Hydrology variable | `kPa\|Pa` |
| `basinarea(km2)` (`#34`) | Drainage basin area (`BERVO:0003518`) | Hydrology variable | `km2\|m2` |
| `classvalue` (IPA permafrost class, `#34`) | Permafrost extent class (`BERVO:0003519`) | Cryosphere variable | `NA` |
| `seasonal origins index` (`#38`) | Seasonal origin index (`BERVO:0003520`) | Stable isotope variable | `1` |

### 4. Leaf photosynthesis, gas exchange, sapflow, and plant traits

| Survey names | BERVO term | Category | `has_units` |
| --- | --- | --- | --- |
| `tleaf`, `ctleaf` (`#25`, `#37`) | Leaf temperature (`BERVO:0003521`) | Plant variable | `Cel\|K` |
| `vpdleaf`, `vpdl` (`#25`, `#37`) | Leaf-to-air vapor pressure deficit (`BERVO:0003522`) | Plant trait variable | `kPa` |
| `gbw`, `blcond` (`#25`, `#37`) | Leaf boundary layer conductance (`BERVO:0003523`) | Plant trait variable | `mmol{H2O}.m-2.s-1\|mol{H2O}.m-2.s-1` |
| `stmrat`, `k` (`#25`, `#37`) | Leaf stomatal ratio (`BERVO:0003524`) | Plant trait variable | `1` |
| `wuei` (`#25`) | Intrinsic water use efficiency (`BERVO:0003525`) | Plant trait variable | `umol{CO2}.mol-1{H2O}` |
| `etr` (`#11`); `j` (`#25`) | Photosynthetic electron transport rate (`BERVO:0003526`) | Plant trait variable | `umol{electron}.m-2.s-1` |
| `phija`, `phiji` (`#25`) | Leaf electron transport quantum yield (`BERVO:0003527`) | Plant trait variable | `mol{electron}.mol-1{photon}` |
| `co2comp` (`#25`) | Leaf carbon dioxide compensation point (`BERVO:0003528`) | Plant trait variable | `umol.mol-1\|Pa` |
| `gammastar25` (`#25`) | Leaf photorespiratory carbon dioxide compensation point (`BERVO:0003529`) | Plant trait variable | `umol.mol-1\|Pa` |
| `alpha` (`#25`) | Leaf photosynthetically active radiation absorptance (`BERVO:0003530`) | Plant trait variable | `1` |
| `topt` (`#37`) | Leaf photosynthetic optimum temperature (`BERVO:0003531`) | Plant trait variable | `Cel\|K` |
| `toptv`, `toptvc` (`#37`) | Leaf maximum carboxylation rate optimum temperature (`BERVO:0003532`) | Plant trait variable | `Cel\|K` |
| `toptj`, `toptjc` (`#37`) | Leaf maximum electron transport rate optimum temperature (`BERVO:0003533`) | Plant trait variable | `Cel\|K` |
| `omega` (`#37`) | Leaf photosynthetic temperature response curve width (`BERVO:0003534`) | Plant trait variable | `K` |
| `jv` (`#37`) | Leaf maximum electron transport to carboxylation rate ratio (`BERVO:0003535`) | Plant trait variable | `umol{electron}.umol-1{CO2}` |
| `co2 flux` (*Sphagnum* shoot photosynthesis, `#11`) | Plant tissue net photosynthetic rate per unit dry mass (`BERVO:0003536`) | Plant trait variable | `nmol{CO2}.g-1{dry_mass}.s-1\|umol{CO2}.g-1{dry_mass}.s-1` |
| `mass per length` (`#11`) | Stem mass per unit length (`BERVO:0003537`) | Plant trait variable | `mg.cm-1\|g.m-1` |
| `facsicle length` (`#25`) | Fascicle length (`BERVO:0003538`) | Plant trait variable | `mm` |
| `facsicle diameter1`, `facsicle diameter2` (`#25`) | Fascicle diameter (`BERVO:0003539`) | Plant trait variable | `mm` |
| `sapflux (cm h-1)`, `sap flux (cm hr-1)` (`#38`) | Sap velocity (`BERVO:0003540`) | Plant rate variable | `cm.h-1\|m.s-1` |
| `fineroots correct` (`#2`) | Fine root net primary production (`BERVO:0003541`) | Belowground net primary production | `g.m-2.a-1\|g{C}.m-2.a-1` |
| `psri` (`#26`) | Plant senescence reflectance index (`BERVO:0003542`) | Spectral vegetation index | `1` |
| `propcanvol` (`#40`) | Crown volume relative change (`BERVO:0003543`) | Plant trait variable | `1` |

### 5. Genomics, community assembly, burn severity, and climate indices

| Survey names | BERVO term | Category | `has_units` |
| --- | --- | --- | --- |
| `genome size` (`#16`, `#28`) | Genome size (`BERVO:0003544`) | Genomic variable | `{bp}\|pg` |
| `gc` (`#16`, `#28`) | Genome GC content (`BERVO:0003545`) | Genomic variable | `1` |
| `completeness` (`#16`, `#28`) | Genome assembly completeness (`BERVO:0003551`) | Genomic variable | `1` |
| `contamination` (`#16`, `#28`) | Genome assembly contamination (`BERVO:0003552`) | Genomic variable | `1` |
| `n50` (`#16`, `#28`) | Genome assembly N50 (`BERVO:0003553`) | Genomic variable | `{bp}` |
| `mean bnti`, `median bnti`, `sd`/`min`/`max`/`skew`/`kurt bnti` (`#30`) | Beta nearest taxon index (`BERVO:0003546`) | Ecology variable | `1` |
| `betadisp` (`#30`) | Beta dispersion (`BERVO:0003547`) | Ecology variable | `1` |
| `surrounding burn severity *` (`#10`) | Burn severity class (`BERVO:0003548`) | Fire variable | `NA` |
| `ai` (climatic P/PET, `#37`) | Aridity index (`BERVO:0003549`) | Climate force variable | `1` |
| `trange wc` (`#37`) | Diurnal air temperature range (`BERVO:0003550`) | Meteorological variable | `K` |

## Points to note

- **Reusing `Bulk electrical conductivity` (`BERVO:0002036`) for EMI apparent conductivity.** Electromagnetic induction datasets (`#29`, `#32`) report apparent electrical conductivity (`ECa` in `mS/m`); because `BERVO:0002036` already defines bulk porous-medium electrical conductivity and carries `apparent electrical conductivity` and `ECa` as synonyms, EMI `ECa` maps directly to `BERVO:0002036` (with `Electromagnetic induction` `BERVO:8001504` as the method concept), while inverted electrical resistivity (`Ohm.m`) and electromagnetic in-phase ratio (`[ppth]`) are added as `Subsurface electrical resistivity` (`BERVO:0003513`) and `Subsurface electromagnetic in-phase ratio` (`BERVO:0003514`).
- **Dedicated `Molecular composition variable` (`BERVO:9000053`), `Genomic variable` (`BERVO:9000054`), and `Dimensionless index` (`BERVO:8001508`).** FT-ICR-MS datasets in ESS-DIVE apply identical CoreMS / EMSL molecular-formula stoichiometry and thermodynamic metrics (`NOSC`, `AI`, `AI_mod`, `DBE`, $\Delta G_{\text{Cox}}$, `O:C`, `H:C`) to surface/groundwater DOM (`#10`) and water-extracted river sediments (`#30`), so `Molecular composition variable` (`BERVO:9000053`) groups `BERVO:0003501`–`BERVO:0003507` independent of environmental matrix, with `Oxidation state` (`BERVO:8001507`) serving as the attribute on `Nominal oxidation state of carbon` (`BERVO:0003501`). Similarly, `Genomic variable` (`BERVO:9000054`) groups all five numeric MAG columns (`genome size`, `gc`, `completeness`, `contamination`, `n50` in `#16` and `#28`: `BERVO:0003544`–`BERVO:0003545`, `BERVO:0003551`–`BERVO:0003553`), linking the three assembly-quality variables to COMO concepts `BERVO:8000484`–`BERVO:8000486` (re-parented under `Sequence property` `BERVO:8000529`) and MIxS terms `MIXS:0000069`/`MIXS:0000072`. `Dimensionless index` (`BERVO:8001508`, under `Physical property`) replaces positional array `Index` (`BERVO:8000488`) in `attributes` across composite dimensionless indices and is applied across `Plant senescence reflectance index` (`BERVO:0003542`) and its eight composite `Spectral vegetation index` siblings (`BERVO:0001969`, `0002303`–`0002305`, `0002307`–`0002308`, `0002310`–`0002311`; backfilling older un-attributed diversity, trophic-state, and terrain index rows such as `BERVO:0001891`, `0001894`, `0001924`, `0001984`–`0001985`, `0002113`–`0002114`, and `0002154` is deferred to a separate ontology-wide pass).
- **Leaf gas-exchange conventions (`BERVO:0003521`, `0003524`, `0003525`, `0003527`, `0003528`, `0003529`).** `Leaf temperature` (`BERVO:0003521`) is placed under `Plant variable` as a state variable parallel to `Bole temperature` (`BERVO:0002321`). `Leaf stomatal ratio` (`BERVO:0003524`) is scoped specifically to the LI-6400/LI-6800 stomatal conductance ratio ($K = g_{sw,1}/g_{sw,2}$) and contrasted with anatomical density ratios (`BERVO:0002469`). In dataset `#25` (`doi:10.15485/2332922`), `leaf_gasex_defined_variables_dd.csv` explicitly defines `WUEi` (`µmol mol-1`) as $A/g_{sw}$, justifying `Intrinsic water use efficiency` (`BERVO:0003525`, related synonyms `iWUE`, `WUEi`, with cross-disambiguation on `BERVO:0002482`), while `Leaf electron transport quantum yield` (`BERVO:0003527`) documents both absorbed-irradiance (`PhiJa`) and incident-irradiance (`PhiJi`) bases related by `Leaf photosynthetically active radiation absorptance` (`BERVO:0003530`). EcoSIM's `BERVO:0000175` (`COMP4`) and `BERVO:0000542` (`CO2CompenPoint_node`, both `umol.L-1`) were clarified to state dissolved aqueous $\text{CO}_2$ in leaf cellular water, distinguishing them from gas-phase `Leaf carbon dioxide compensation point` (`BERVO:0003528`, `umol.mol-1|Pa`), and pre-existing `C4 photosynthesis` (`BERVO:8000169`) was re-parented under `Photosynthesis` (`BERVO:8001484`).
- **Bulk `Soil matric potential`, dimensionless `Soil water pF`, `Water gauge pressure`, and carbon-mass `FFCO2`.** Retention-curve datasets (`#14`) pair volumetric water content with matric suction expressed on the logarithmic `pF` scale ($\log_{10}|h_{\text{cm H}_2\text{O}}|$). `Soil matric potential` (`BERVO:0003510`, `kPa|MPa`, `part_ofs = Soil water potential`) provides the bulk-soil counterpart to micropore-scoped `BERVO:0001750` and opposite-signed `Soil capillary pressure` (`BERVO:0001872`), while `Soil water pF` (`BERVO:0003511`, `has_units = 1`) captures the dimensionless logarithmic transform. Vented transducer `diff press` (`#31`) is named `Water gauge pressure` (`BERVO:0003516`) alongside `Total water pressure` (`BERVO:0003517`), and road-segment `FFCO2` (`#36`) is named `Fossil fuel carbon dioxide carbon mass emission rate` (`BERVO:0003496`, `t{C}.a-1|kg{C}.s-1`) to make its elemental-carbon mass basis explicit in the label.
- **Disambiguating `Burn severity class` and `Genome GC content`.** Because `Fire severity` (`BERVO:8000945`) already carries `burn severity` as a concept synonym and `Clayey gravel` (`BERVO:8001047`) carries USCS symbol `GC`, the new categorical fire variable is named `Burn severity class` (`BERVO:0003548`, with `contexts = Fire` matching the `Fire variable` family convention) and `Genome GC content` (`BERVO:0003545`) uses `DNA GC content` rather than bare `GC`.
- **Unmapped survey columns:** LI-6800/LI-6400XT cuvette hardware, IRGA cell-matching, and valve/board diagnostics (`#25`, `#37`), closed-chamber headspace time series and flux-fit $R^2$/RMSE/SE diagnostics (`#14`, `#23`, `#26`, `#27`, `#30`), UAS/GNSS/IMU PPK flight and camera telemetry (`#6`, `#32`, `#35`), CS655 raw period/voltage-ratio probe diagnostics (`#27`), FT-ICR-MS per-sample peak matrices, DI water blanks, and mass-calibration error columns (`#10`, `#30`), ESS-DIVE DD/FLMD/methods schema headers, database accessions (`#16`, `#28`), taxonomic strings, and sample/plot identifiers were left unmapped as instrument diagnostics or package metadata.
