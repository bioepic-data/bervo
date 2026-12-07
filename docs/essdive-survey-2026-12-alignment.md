# Alignment with an ESS-DIVE survey (December 2026)

In December 2026, a second random survey of 20 public [ESS-DIVE](https://ess-dive.lbl.gov/) datasets was run with [TROWEL](https://github.com/bioepic-data/trowel) to test BERVO's coverage across a broader sample of environmental data packages (following the 10-dataset survey in [Alignment with an ESS-DIVE survey](essdive-survey-alignment.md)).

## Sampling and extraction

- **Catalogue size:** 1,606 public ESS-DIVE packages.
- **Eligible pool:** 617 packages published on or after `2023-12-07` (`SEED = 20261207`), excluding the 10 DOIs from the October 2026 survey.
- **Sampled datasets:** 20 randomly selected datasets, all 20 of which supplied variable metadata via `trowel get-essdive-metadata` and `trowel get-essdive-variables` (1,083 data-dictionary rows; 1,101 extracted variable-name rows, 928 with definitions).

| # | DOI | Year | Dataset |
| --- | --- | --- | --- |
| 1 | `doi:10.25581/spruce.105/1924666` | 2023 | SPRUCE Sphagnum Phytobiome Responses to Whole Ecosystem Warming and Elevated Atmospheric CO2 in July, 2017–2021 |
| 2 | `doi:10.5440/1177857` | 2024 | Active Layer and Moisture Measurements for Intensive Site 0 and 1, Utqiagvik (Barrow), Alaska |
| 3 | `doi:10.15485/1969563` | 2025 | Electrical Resistivity Tomography data from 2016 to 2018 at the Lower Montane site in the East River Watershed, Colorado |
| 4 | `doi:10.5440/1785119` | 2024 | Shrub Seedling Experiment: Environmental Conditions, Vegetation Composition, and Seedling Recruitment, Seward Peninsula, Alaska, 2018–2019 |
| 5 | `doi:10.15485/2588618` | 2025 | COMPASS-FME Terrestrial Ecosystem Manipulation to Probe the Effects of Storm Treatments (TEMPEST) Experiment Level 1 Sensor Data v2-1 |
| 6 | `doi:10.15485/2502101` | 2025 | Integrated Hourly Meteorological Database of 20 Meteorological Stations (1981–2022) for Watershed Function SFA Hydrological Modeling |
| 7 | `doi:10.5440/1970774` | 2023 | Machine learning predictions of near-surface permafrost extent at Teller 27, Teller 47, and the Kougarok 64 Hillslope sites on the Seward Peninsula, Alaska: Supporting Data |
| 8 | `doi:10.15485/2566016` | 2025 | Changuinola peat soil characteristics and gas emission raw data October 2019 |
| 9 | `doi:10.15485/3362691` | 2026 | Water Observations of Flow/No-Flow for the East-Taylor Watershed, Colorado (June–July 2025 and 2026) |
| 10 | `doi:10.15485/2447894` | 2024 | Soil properties and root characteristics across four lowland Panamanian forests from 0–1 m soil depths |
| 11 | `doi:10.15485/3376169` | 2026 | Soil Temperature Sensor Data, 2025, Five sites in Knoxville, Tennessee |
| 12 | `doi:10.15485/3022760` | 2026 | Surface Water Quality Data from Beaver-Impacted Streams; Trail Creek and East River, Colorado 2025 |
| 13 | `doi:10.15485/3024414` | 2026 | Effects of 9.5 years warming on SOC concentration and composition in bulk soil and density fractions |
| 14 | `doi:10.15485/2589513` | 2025 | Redox potential in Typha-dominated tidal brackish marsh, PIE LTER, Plum Island Sound, MA, June–December 2022 |
| 15 | `doi:10.5440/1523844` | 2024 | Vegetation Warming Experiment: Thaw Depth and dGPS locations, Barrow, Alaska, 2018 |
| 16 | `doi:10.15485/17308517` | 2026 | Production of CO2 from an Arctic tundra incubation study, Kougarok Fire Complex, Alaska, 2023 |
| 17 | `doi:10.15485/2575230` | 2025 | Groundwater elevation data for monitoring wells within the East and Taylor River basins, Colorado (USA) |
| 18 | `doi:10.15485/3025481` | 2026 | Data and script associated with "Shifts in Rain-Snow Partitioning Drive Faster Water Transit Times in the US Pacific Northwest" |
| 19 | `doi:10.15485/3372419` | 2026 | Zero Resistance Ammetry (ZRA) Measurements of Sediment Electrochemical Gradients, Old Woman Creek, Ohio, USA, June–November 2022 |
| 20 | `doi:10.15485/2998330` | 2025 | Upland tidal brackish marsh specific conductivity and salinity measurements, PIE LTER, Plum Island Sound, MA, 2023 |

## Existing BERVO coverage

Most variables across the 20 datasets already mapped cleanly to existing BERVO terms, including:

- **Meteorology & hydrology (`#6`, `#17`, `#18`, `#20`):** air temperature (`BERVO:0001370`), relative humidity, precipitation, wind speed and components, VPD, dew point, solar radiation, snow depth, SWE, streamflow (`BERVO:0001993`), water δ¹⁸O (`BERVO:0002223`), water δ²H (`BERVO:0002224`), specific conductivity, and salinity.
- **Soil, permafrost & redox (`#1`, `#2`, `#4`, `#7`, `#11`, `#14`, `#15`, `#16`):** soil temperature, volumetric water content, thaw depth, NDVI, canopy height, pH, loss on ignition, soil redox potential (`BERVO:0002857`), burn status (`BERVO:0002134`), time since fire (`BERVO:0002135`), and number of fires (`BERVO:0002136`).
- **Major water-quality analytes (`#12`):** dissolved Ca, Mg, Na, K, Cl, SO₄, F, Br, Al, Mn, Fe, SiO₂, NO₃, NO₂, PO₄, DIC, DOC, DO, water redox potential (`BERVO:0002830`), and water electrical conductivity (`BERVO:0002313`).
- **Existing concepts reused:** `Electric current` (`BERVO:8000821`), `Voltage` (`BERVO:8000822`), `Relative permittivity` (`BERVO:8000818`), `Carbon-14` (`BERVO:8001425`), `Carbon-13` (`BERVO:8001063`), `Nitrogen-15` (`BERVO:8000632`), `Deuterium` (`BERVO:8000631`), `Oxygen-18` (`BERVO:8000633`), and the 13 trace-metal element concepts (`Arsenic` through `Zinc`, all except `Lithium`).

## New concepts and grouping classes added

Nine supporting concepts (`BERVO:8001468`–`BERVO:8001476`) and one grouping class (`BERVO:9000052`) were added:

| BERVO term | ID | Parent | Cross-reference |
| --- | --- | --- | --- |
| Lithium | `BERVO:8001468` | Element | `CHEBI:30145` |
| Free light fraction | `BERVO:8001469` | Particulate organic matter | |
| Occluded light fraction | `BERVO:8001470` | Particulate organic matter | |
| Heavy fraction | `BERVO:8001471` | Mineral-associated organic matter | |
| Electrical resistance | `BERVO:8001472` | Resistance | |
| Electrical resistivity tomography | `BERVO:8001473` | Method | |
| Time-domain reflectometry | `BERVO:8001474` | Method | |
| Diffuse reflectance infrared Fourier transform spectroscopy | `BERVO:8001475` | Method | `CHMO:0000645` |
| Zero-resistance ammetry | `BERVO:8001476` | Method | |
| Radioisotope variable | `BERVO:9000052` | Variable | |

## New variables added

Thirty-seven variable terms (`BERVO:0003360`–`BERVO:0003396`) were added across five groups:

### 1. Isotopes and radiocarbon

| Survey names | BERVO term | Category | `has_units` |
| --- | --- | --- | --- |
| `d_excess` (`#18`) | Deuterium excess (`BERVO:0003360`) | Stable isotope variable | `[ppth]` |
| `14c`, `doc 14c`, `co2 14c`, `ch4 14c` (`#8`) | Delta carbon-14 (`BERVO:0003361`) | Radioisotope variable | `[ppth]` |
| `13c` (atom % 13C, `#1`) | Carbon-13 atom percent (`BERVO:0003362`) | Stable isotope variable | `1` |
| `15n` (atom % 15N, `#1`) | Nitrogen-15 atom percent (`BERVO:0003363`) | Stable isotope variable | `1` |
| `flf d13c`, `olf d13c`, `hf d13c`, bulk SOC `d13c` (`#13`) | Soil organic carbon delta carbon-13 (`BERVO:0003364`) | Delta carbon-13 | `[ppth]` |

### 2. SOM density fractions, DRIFTS, and microbial rates

| Survey names | BERVO term | Category | `has_units` |
| --- | --- | --- | --- |
| `flf c` (`#13`) | Free light fraction organic carbon content (`BERVO:0003365`) | Soil particulate organic carbon content | `g{C}.kg-1` |
| `olf c` (`#13`) | Occluded light fraction organic carbon content (`BERVO:0003366`) | Soil particulate organic carbon content | `g{C}.kg-1` |
| `hf c` (`#13`) | Heavy fraction organic carbon content (`BERVO:0003367`) | Soil mineral-associated organic carbon content | `g{C}.kg-1` |
| `dsi` (`#13`) | DRIFTS stability index (`BERVO:0003368`) | Soil organic matter variable | `1` |
| `n fixation` (`#1`) | Soil nitrogen fixation rate (`BERVO:0003369`) | Soil biogeochemistry variable | `nmol{N}.g-1.h-1` |

### 3. Electrochemistry and subsurface geophysics

| Survey names | BERVO term | Category | `has_units` |
| --- | --- | --- | --- |
| `ka` (`#2`, `#4`) | Soil apparent dielectric permittivity (`BERVO:0003370`) | Soil variable | `1` |
| `potential mv` (`#19`) | Sediment electrochemical potential (`BERVO:0003371`) | Sediment variable | `mV` |
| `r ohm` (`#3`) | Subsurface electrical resistance (`BERVO:0003372`) | Geology variable | `Ohm` |
| `contactr ohm` (`#3`) | Electrode contact resistance (`BERVO:0003373`) | Geology variable | `Ohm` |
| `meas v v` (`#3`) | Subsurface electric potential (`BERVO:0003374`) | Geology variable | `V` |
| `meas c ma` (`#3`) | Subsurface electric current (`BERVO:0003375`) | Geology variable | `mA` |

### 4. Dissolved trace elements and water quality

Fourteen dissolved trace-element variables (`BERVO:0003376`–`BERVO:0003389`, all `Water quality variable`, `ug.L-1`, `measured_ins = Water`) were added for dataset `#12`, each cross-referenced to its exact `ODM2:variablename/<element>Dissolved` term:

- `BERVO:0003376` Dissolved arsenic concentration (`ODM2:variablename/arsenicDissolved`)
- `BERVO:0003377` Dissolved barium concentration (`ODM2:variablename/bariumDissolved`)
- `BERVO:0003378` Dissolved boron concentration (`ODM2:variablename/boronDissolved`)
- `BERVO:0003379` Dissolved cadmium concentration (`ODM2:variablename/cadmiumDissolved`)
- `BERVO:0003380` Dissolved chromium concentration (`ODM2:variablename/chromiumDissolved`)
- `BERVO:0003381` Dissolved cobalt concentration (`ODM2:variablename/cobaltDissolved`)
- `BERVO:0003382` Dissolved copper concentration (`ODM2:variablename/copperDissolved`)
- `BERVO:0003383` Dissolved lead concentration (`ODM2:variablename/leadDissolved`)
- `BERVO:0003384` Dissolved lithium concentration (`ODM2:variablename/lithiumDissolved`)
- `BERVO:0003385` Dissolved molybdenum concentration (`ODM2:variablename/molybdenumDissolved`)
- `BERVO:0003386` Dissolved nickel concentration (`ODM2:variablename/nickelDissolved`)
- `BERVO:0003387` Dissolved strontium concentration (`ODM2:variablename/strontiumDissolved`)
- `BERVO:0003388` Dissolved titanium concentration (`ODM2:variablename/titaniumDissolved`)
- `BERVO:0003389` Dissolved zinc concentration (`ODM2:variablename/zincDissolved`)

Plus two water-quality operational/carbon variables from dataset `#12`:

| Survey names | BERVO term | Category | `has_units` |
| --- | --- | --- | --- |
| `npoc` (`#12`) | Non-purgeable organic carbon concentration (`BERVO:0003390`) | Water quality variable | `mg{C}.L-1` |
| `filter size` (`#12`) | Sample filter pore size (`BERVO:0003391`) | Water quality variable | `um` |

### 5. Stream hydrology, snow phenology, and fire history

| Survey names | BERVO term | Category | `has_units` |
| --- | --- | --- | --- |
| `streamflow presence absence` (`#9`) | Streamflow presence (`BERVO:0003392`) | Hydrology variable | `NA` |
| `stream or ponded area width measurement` (`#9`) | Stream width (`BERVO:0003393`) | Hydrology variable | `m` |
| `stream or ponded area depth measurement` (`#9`) | Stream depth (`BERVO:0003394`) | Water depth | `m` |
| `snow` (last day of snow cover, `#7`) | Last day of snow cover (`BERVO:0003395`) | Snow variable | `1` |
| `ylf` (year of last fire, `#16`) | Year of last fire (`BERVO:0003396`) | Fire variable | `NA` |

## Points to note

- **Radiocarbon (`Delta carbon-14`) sits under `Radioisotope variable`.** Following the decision recorded in [Alignment with an ESS-DIVE survey](essdive-survey-alignment.md), carbon-14 is radioactive rather than stable, so `Radioisotope variable` (`BERVO:9000052`) was added as a dedicated grouping class under `Variable`, with `Delta carbon-14` (`BERVO:0003361`) as its first child.
- **Method-agnostic variable labels (and one genuinely method-defined index).** Following BERVO's method-agnostic principle (issue #78), ERT survey columns (`meas v v`, `meas c ma`, `r ohm`) are named `Subsurface electric potential`, `Subsurface electric current`, and `Subsurface electrical resistance` rather than `Measured ...`, while `Electrical resistivity tomography` (`BERVO:8001473`), `Time-domain reflectometry` (`BERVO:8001474`), `Diffuse reflectance infrared Fourier transform spectroscopy` (`BERVO:8001475`), and `Zero-resistance ammetry` (`BERVO:8001476`) are added as `Method` concepts for dataset metadata. `DRIFTS stability index` (`BERVO:0003368`) is explicitly defined as a DRIFTS-specific spectroscopic peak-area ratio.
- **Mass concentration units (`ug.L-1`) for trace elements.** While major water-quality ions in BERVO use molar units (`umol.L-1`), dissolved trace metals are conventionally reported in mass concentration (`ug.L-1`) across ESS-DIVE and water-quality datasets, so the 14 trace-element variables use `ug.L-1`.
- **Intentionally empty `measurement_ofs` on `Electrode contact resistance` (`BERVO:0003373`).** Unlike its three ERT siblings (`measurement_ofs: Subsurface`), contact resistance is a property of the electrode–subsurface interface and BERVO has no `Electrode` concept, so `measurement_ofs` is deliberately left empty.
- **Unmapped survey columns:** Taxon-specific percent cover columns (`#4`), QC flags (`f oos`, `f mad`, `f oob` in `#5`), dGPS dilution-of-precision diagnostics (`pdop`, `hdop` in `#15`), qualitative field notes (`observation of iron seeps`, `observation of natural beaver structures` in `#9`), and dataset/sample identifiers were left unmapped as dataset metadata or diagnostics.
