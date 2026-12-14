# Alignment with the FLUXNET La Thuile 2007 Synthesis Dataset

The [FLUXNET La Thuile 2007 Synthesis Dataset](https://fluxnet.org/data/la-thuile-dataset/)
harmonized eddy covariance flux, micrometeorological, derived hydrological/ecophysiological,
and site ancillary (BADM) data across global regional flux networks. This page documents how
every La Thuile variable maps to BERVO, building on the existing
[Alignment with AmeriFlux](ameriflux-alignment.md) (which already covers FP-Standard, BADM,
and FLUXNET2015 FULLSET) and adding the derived ecophysiological, hydrological, and
processing-method terms specific to La Thuile.

## Sources

Official La Thuile specification files fetched from `https://fluxnet.org/data/la-thuile-dataset/`
on 2026-12-14:

| File | Scope | Size |
| --- | --- | --- |
| `NewHourly.xls` | Half-hourly flux/met synthesis file columns | 103 columns (4 time, 56 science/derived, 43 quality/derivation flags) |
| `NewDaily.xls` | Daily flux/met & derived ecophysiological columns | 124 columns (2 time, 92 science/derived, 30 quality/derivation flags) |
| `NewDatumTypes.xls` | Database/datacube datumtypes & half-hourly/daily/yearly aggregations | 32 Core + 21 non-Core datumtypes |
| `LevelDecoder.xls` | Crosswalk across AmeriFlux L2, L3, L4, and La Thuile half-hourly columns | 240 rows |
| `Ancdecode.xls` | Ancillary and BADM variable definitions | 153 variable rows across 8 groups |
| `VegTypeIGBP.xls` | IGBP vegetation classification codes | 17 standard classes + `UNC` (unclassified) |
| `CommonAnc_LATEST.xls` | Site-level common ancillary metadata table | 16 site metadata columns |

## Existing BERVO coverage

Because BERVO already aligns with AmeriFlux FP-Standard, FLUXNET2015 FULLSET, and BADM
([Alignment with AmeriFlux](ameriflux-alignment.md)), the vast majority of La Thuile's
core flux, meteorological, radiation, soil, and BADM ancillary variables mapped directly
to existing BERVO terms:

- **Core carbon, energy & meteorological fluxes:** `NEE_f` (`BERVO:0002258`), `GPP_f`
  (`BERVO:0001962`), `Reco` (`BERVO:0001963`), `LE_f` (`BERVO:0001953`), `H_f`
  (`BERVO:0001954`), `G_f` (`BERVO:0001952` / `BERVO:0002257`), `Ecov_*` (`BERVO:0001947`),
  `Epot_*` (`BERVO:0001948`), `Ta_f`/`Tair_min_f`/`Tair_max_f` (`BERVO:0001370`), `VPD_f`/`VPDday_f`
  (`BERVO:0001913`), `Rh` (`BERVO:0001910`), `Precip_f`/`Precip8`/`30`/`60` (`BERVO:0001908`),
  `WS_f` (`BERVO:0001372`), `WD` (`BERVO:0001916`), `ustar` (`BERVO:0001906`), `ZL`
  (`BERVO:0002269`), `CO2` (`BERVO:0002226`), and `H2O` (`BERVO:0002232`).
- **Radiation & canopy optics:** `Rg_f`/`SWin` (`BERVO:0001867`), `Rg_pot` (`BERVO:0002323`),
  `Rd` (`BERVO:0001403`), `Rr`/`SWout` (`BERVO:0001938`), `Rn_f` (`BERVO:0001932`), `LWin`
  (`BERVO:0001380`), `LWout` (`BERVO:0001936`), `PPFD_f` (`BERVO:0001927`), `PPFDbc`
  (`BERVO:0002286`), `PPFDd` (`BERVO:0001405`), `PPFDr` (`BERVO:0001937`), and `FAPAR`
  (`BERVO:0002280`).
- **Soil state & bucket storage:** `Ts1_f`/`Ts2_f` (`BERVO:0001477`), `SWC1_f`/`SWC2_f`
  (`BERVO:0001743`), and `H2Ostor1`/`H2Ostor2`/`H2Ostor*_hWHC` (`BERVO:0002984` Soil
  moisture liquid water equivalent thickness / `BERVO:0003407` Soil layer moisture liquid
  water equivalent thickness).
- **Ancillary / BADM & controlled vocabularies:** Nearly all scientific rows in
  `Ancdecode.xls` — soil texture (`CLAY_PERC`, `SAND_PERC`, `SILT_PERC`, `ROCK_PERC` →
  `BERVO:0002038`), `SOIL_WATER_CAP` (`BERVO:0002170`), `SOIL_BD` (`BERVO:0001535`),
  `SOIL_C`/`SOIL_N`/`SOIL_PH_*`, `SOIL_DEPTH` (`BERVO:0002037`), `SOIL_THICKNESS`
  (`BERVO:0000975` Thickness of soil layer, broadened with `Parents = Soil variable` and
  `m|cm`), `DEP_N_*`
  (`BERVO:0002348`–`0002350`), foliar/litter/root/wood C and N (`BERVO:0002339`–`0002340`),
  `LMA` (`BERVO:0002185`), phenology event dates (`BUDBK`, `COT`, `FLOWER`, `LEAFFULL`,
  `LEAFOFF`, `LEAFSEN` → `BERVO:0002352` + `BERVO:8001195`–`8001200`), stand age (`ASA`,
  `MinSA`, `MSA` → `BERVO:0002336`), `WOOD_INCR` (`BERVO:0002443`), `AG_NPP`/`AG_PROD_*`
  (`BERVO:0002341`), `FR_PROD` (`BERVO:0003541`), `RT_PROD` (`BERVO:0002342`), `LIT_PROD`
  (`BERVO:0002343`), `NEP` (`BERVO:0002347`), `AG_BIOMASS_*`/`SNAG` (`BERVO:0001970`–`0001971`),
  `CWD`/`FWD`/`LIT_MASS`/`ST_MASS`/`CROP_RESID` (`BERVO:0002338`), `HEIGHTC` (`BERVO:0001967`),
  `LAI*` (`BERVO:0001879`), `SPP_O_PERC`/`SPP_U_PERC` (`BERVO:0001834`), `USTAR_PI`
  (`BERVO:0002324`), all 17 standard IGBP land cover classes (`BERVO:8001106`–`8001122`), and
  all 29 Köppen climate classes (`BERVO:8001125`–`8001153`) — were already represented.

## New supporting concepts added

Eight supporting concepts (`BERVO:8001525`–`BERVO:8001532`) were added to cover La Thuile's
gap-filling and evapotranspiration/conductance methods, diurnal aggregation windows, and
moving-window averages:

| BERVO term | ID | Parent | Cross-reference | Role in La Thuile |
| --- | --- | --- | --- | --- |
| Artificial neural network gap-filling | `BERVO:8001525` | Gap-filling method | | ANN gap-filling (Papale & Valentini 2003); `NEE_f_delta`, `GPP_f_delta` (`ANN - MDS`) |
| Penman method | `BERVO:8001526` | Method | | `Epot_viaRn`, `Epot_viaLE_H`, `Epot_viaRg`, `Epot_f` |
| Priestley-Taylor method | `BERVO:8001527` | Method | | `EpotPT_viaRn`, `EpotPT_viaLE_H`, `EpotPT_day_viaRn` |
| Penman-Monteith method | `BERVO:8001528` | Method | | Inverted for `gsurf_viaRn`, `gsurf_viaLE_H`, `gsurf_viaRg`, `gsurf_f` |
| Morning | `BERVO:8001529` | Daytime | `NCIT:C64934` | `*_mor_f` (09:00–11:00 local time) |
| Afternoon | `BERVO:8001530` | Daytime | `NCIT:C64935` | `*_aft_f` (13:00–15:00 local time) |
| Midnight | `BERVO:8001531` | Nighttime | | `NEE_midnight_f` (23:00–01:00 local time) |
| Running mean | `BERVO:8001532` | Mean | `OBI:0200056` | `Precip8`/`30`/`60`, `wbal_act8`/`30`/`60` |

## New variables added

Ten variable terms (`BERVO:0004343`–`BERVO:0004352`) were added for La Thuile's derived
hydrological, ecophysiological, and ancillary quantities that had no direct equivalent in BERVO:

| La Thuile codes | BERVO term | Category | `has_units` |
| --- | --- | --- | --- |
| `wbal_clim` | Climatic water balance (`BERVO:0004343`) | Soil and water variable | `mm\|mm.d-1\|mm.a-1` |
| `wbal_act`, `wbal_act8`/`30`/`60` | Actual water balance (`BERVO:0004344`) | Soil and water variable | `mm\|mm.d-1\|mm.a-1` |
| `wdef_cum` | Cumulative water deficit (`BERVO:0004345`) | Soil and water variable | `mm` |
| `WUE_GPP`, `a_GPP_Ecov` | Ecosystem water use efficiency (`BERVO:0004346`) | Ecology variable | `umol{CO2}.mmol-1{H2O}\|g{C}.kg-1{H2O}` |
| `WUE_NEE`, `a_NEE_Ecov` | Net ecosystem water use efficiency (`BERVO:0004347`) | Ecology variable | `umol{CO2}.mmol-1{H2O}\|g{C}.kg-1{H2O}` |
| `RUE_GPP`, `a_GPP_Rg` | Ecosystem radiation use efficiency (`BERVO:0004348`) | Ecology variable | `g{C}.MJ-1\|umol{CO2}.J-1` |
| `RUE_NEE`, `a_NEE_Rg` | Net ecosystem radiation use efficiency (`BERVO:0004349`) | Ecology variable | `g{C}.MJ-1\|umol{CO2}.J-1` |
| `gsurf_f`, `gsurf_via*`, `gsurf_mor/mid/aft_f` | Surface conductance (`BERVO:0004350`) | Land surface variable | `mmol{H2O}.m-2.s-1` |
| `Drain`, `Drain_hWHC` | Soil water drainage (`BERVO:0004351`) | Soil and water variable | `mm\|mm.d-1\|mm.a-1` |
| `CR_PROD` | Coarse root net primary production (`BERVO:0004352`) | Belowground net primary production | `g.m-2.a-1\|g{C}.m-2.a-1` |

## Flux/met datumtype mapping (`NewHourly.xls`, `NewDaily.xls`, `NewDatumTypes.xls`)

Every science datumtype in the La Thuile half-hourly, daily, and yearly synthesis files
resolves to a BERVO variable plus optional processing/temporal concepts:

| Datumtype | La Thuile columns | Half-hourly / Daily units | BERVO term | Qualifiers / methods |
| --- | --- | --- | --- | --- |
| `CO2` | `CO2` | `umol mol-1` | `BERVO:0002226` Carbon dioxide mole fraction in wet air | |
| `Drain` | `Drain`, `Drain_hWHC` | `mm` / `mm d-1` | `BERVO:0004351` Soil water drainage | two-layer bucket model (40/110 or 40/260 mm WHC) |
| `Ecov` | `Ecov_mor_f`, `Ecov_mid_f`, `Ecov_aft_f` | `mm h-1` | `BERVO:0001947` Evapotranspiration flux | Gap-filled, Morning / Midday / Afternoon |
| `Epot` | `Epot_f`, `Epot_viaRn`, `Epot_viaLE_H`, `Epot_viaRg`, `EpotPT_viaRn`, `EpotPT_viaLE_H`, `EpotPT_day_viaRn` | `mm h-1` / `mm d-1` | `BERVO:0001948` Potential evapotranspiration | Penman method (`Epot_*`) or Priestley-Taylor method (`EpotPT_*`) |
| `FAPAR` | `FAPAR` | `%` | `BERVO:0002280` Fraction of absorbed photosynthetically active radiation | BERVO unit `1` |
| `G` | `G_f` | `W m-2` / `MJ m-2 d-1` | `BERVO:0001952` Ground heat flux | Gap-filled |
| `GPP` | `GPP_f`, `GPP_f_delta`, `GPP_mor_f`, `GPP_mid_f`, `GPP_aft_f` | `umolCO2 m-2 s-1` / `gC m-2 d-1` | `BERVO:0001962` Gross primary production rate | Gap-filled, Nighttime flux partitioning; `_delta` = ANN minus MDS; Morning / Midday / Afternoon |
| `gsurf` | `gsurf_f`, `gsurf_viaRn`, `gsurf_viaLE_H`, `gsurf_viaRg`, `gsurf_mor_f`, `gsurf_mid_f`, `gsurf_aft_f` | `mmol m-2 s-1` | `BERVO:0004350` Surface conductance | Penman-Monteith method; Morning / Midday / Afternoon |
| `H` | `H_f`, `H_f_unc`, `H_mor_f`, `H_mid_f`, `H_aft_f` | `W m-2` / `MJ m-2 d-1` | `BERVO:0001954` Sensible heat flux | Gap-filled; Morning / Midday / Afternoon |
| `H2O` | `H2O` | `mmol mol-1` | `BERVO:0002232` Water vapor mole fraction in wet air | |
| `H2Ostor` | `H2Ostor1`, `H2Ostor2`, `H2Ostor1_hWHC`, `H2Ostor2_hWHC` | `mm` | `BERVO:0002984` Soil moisture liquid water equivalent thickness | upper/lower layer of two-layer bucket model |
| `LE` | `LE_f`, `LE_f_unc` | `W m-2` / `MJ m-2 d-1` | `BERVO:0001953` Latent heat flux | Gap-filled |
| `LWin` | `LWin` | `W m-2` / `MJ m-2 d-1` | `BERVO:0001380` Sky longwave radiation | |
| `LWout` | `LWout` | `W m-2` / `MJ m-2 d-1` | `BERVO:0001936` Outgoing longwave radiation | |
| `NEE` | `NEE_f`, `NEE_f_delta`, `NEE_f_unc`, `NEE_mor_f`, `NEE_mid_f`, `NEE_aft_f`, `NEE_night_f`, `NEE_midnight_f` | `umolCO2 m-2 s-1` / `gC m-2 d-1` | `BERVO:0002258` Net ecosystem exchange | Gap-filled, Marginal distribution sampling / Artificial neural network gap-filling; Morning / Midday / Afternoon / Nighttime / Midnight |
| `PPFD` | `PPFD_f` | `umol m-2 s-1` / `mol m-2 d-1` | `BERVO:0001927` Photosynthetic photon flux density | Gap-filled |
| `PPFDbc` | `PPFDbc` | `umol m-2 s-1` / `mol m-2 d-1` | `BERVO:0002286` Below-canopy incoming photosynthetic photon flux density | |
| `PPFDd` | `PPFDd` | `umol m-2 s-1` / `mol m-2 d-1` | `BERVO:0001405` Diffuse photosynthetically active radiation | |
| `PPFDr` | `PPFDr` | `umol m-2 s-1` / `mol m-2 d-1` | `BERVO:0001937` Outgoing photosynthetically active radiation | |
| `Precip` | `Precip_f`, `Precip8`, `Precip30`, `Precip60` | `mm` / `mm d-1` | `BERVO:0001908` Precipitation amount | Gap-filled; Running mean (8-, 30-, 60-day) |
| `Rd` | `Rd` | `W m-2` / `MJ m-2 d-1` | `BERVO:0001403` Diffuse shortwave radiation | |
| `Reco` | `Reco`, `Reco_E0_100`, `Reco_E0_200`, `Reco_E0_300` | `umolCO2 m-2 s-1` / `gC m-2 d-1` | `BERVO:0001963` Ecosystem respiration flux | Nighttime flux partitioning (Reichstein et al. 2005) |
| `Rg` | `Rg_f` | `W m-2` / `MJ m-2 d-1` | `BERVO:0001867` Incoming shortwave radiation | Gap-filled |
| `Rh` | `Rh` | `%` | `BERVO:0001910` Air relative humidity | |
| `Rn` | `Rn_f` | `W m-2` / `MJ m-2 d-1` | `BERVO:0001932` Net radiation | Gap-filled |
| `Rpot` | `Rg_pot` | `W m-2` / `MJ m-2 d-1` | `BERVO:0002323` Potential incoming shortwave radiation | |
| `Rr` | `Rr` | `W m-2` / `MJ m-2 d-1` | `BERVO:0001938` Outgoing shortwave radiation | |
| `RUE` | `RUE_GPP`, `RUE_NEE`, `a_GPP_Rg`, `a_NEE_Rg` | `gC MJ-1` | `BERVO:0004348` Ecosystem radiation use efficiency (`GPP/Rg`), `BERVO:0004349` Net ecosystem radiation use efficiency (`NEE/Rg`) | `a_*_Rg` are linear regression slopes ($R_g < 250\ \text{W m}^{-2}$); `a_sig_*_Rg` carry Standard error |
| `SWC` | `SWC1_f`, `SWC2_f` | `%` / `m3 m-3` | `BERVO:0001743` Volumetric water content | Gap-filled; upper/lower soil layer |
| `SWin` | `SWin` | `W m-2` / `MJ m-2 d-1` | `BERVO:0001867` Incoming shortwave radiation | |
| `SWout` | `SWout` | `W m-2` / `MJ m-2 d-1` | `BERVO:0001938` Outgoing shortwave radiation | |
| `Ta` | `Ta_f`, `Tair_min_f`, `Tair_max_f` | `°C` | `BERVO:0001370` Air temperature | Gap-filled; Minimum / Maximum |
| `Ts` | `Ts1_f`, `Ts2_f` | `°C` | `BERVO:0001477` Soil temperature | Gap-filled; upper/lower soil layer |
| `ustar` | `ustar` | `m s-1` | `BERVO:0001906` Friction velocity | |
| `VPD` | `VPD_f`, `VPDday_f` | `hPa` | `BERVO:0001913` Vapor pressure deficit | Gap-filled; Daytime (`VPDday_f`) |
| `wbal` | `wbal_clim`, `wbal_act`, `wbal_act8`, `wbal_act30`, `wbal_act60` | `mm` / `mm d-1` | `BERVO:0004343` Climatic water balance (`wbal_clim`), `BERVO:0004344` Actual water balance (`wbal_act*`) | Running mean (8-, 30-, 60-day) |
| `wdef` | `wdef_cum` | `mm` | `BERVO:0004345` Cumulative water deficit | Cumulative; annual summary is yearly Maximum |
| `WD` | `WD` | `degree` | `BERVO:0001916` Near-surface wind direction | |
| `WS` | `WS_f` | `m s-1` | `BERVO:0001372` Measured wind speed | Gap-filled |
| `WUE` | `WUE_GPP`, `WUE_NEE`, `a_GPP_Ecov`, `a_NEE_Ecov` | `umol mmol-1` | `BERVO:0004346` Ecosystem water use efficiency (`GPP/ET`), `BERVO:0004347` Net ecosystem water use efficiency (`NEE/ET`) | `a_*_Ecov` are linear regression slopes; `a_sig_*_Ecov` carry Standard error |
| `ZL` | `ZL` | `(none)` | `BERVO:0002269` Monin-Obukhov stability parameter | |

## Points to note

- **Signed water balance vs. non-negative water deficit (`BERVO:0004343`–`0004345` vs. `BERVO:0001896`).**
  `Climatic water balance` (`wbal_clim = P - PET`) and `Actual water balance` (`wbal_act = P - ET`)
  are signed water budgets (positive for surplus, negative for deficit), whereas `Climatic water deficit`
  (`BERVO:0001896`) is defined specifically as `PET - AET` (unmet evaporative demand). `Cumulative water
  deficit` (`wdef_cum`, `BERVO:0004345`) tracks the running cumulative excess of evapotranspiration over
  precipitation reset to zero at the start of each calendar year (its yearly maximum is the annual
  maximum cumulative water deficit).
- **Ecosystem-scale vs. leaf-level water-use and radiation-use efficiency (`BERVO:0004346`–`0004349`).**
  Existing `Photosynthetic water use efficiency` (`BERVO:0002482`, $A/E$) and `Intrinsic water use
  efficiency` (`BERVO:0003525`, $A/g_{sw}$) are leaf-level plant traits. At the ecosystem scale,
  evapotranspiration includes soil and canopy evaporation in addition to transpiration, and GPP-based
  vs. NEE-based efficiencies are physically distinct (NEE includes ecosystem respiration and changes
  sign), motivating four distinct ecosystem-scale terms: `Ecosystem water use efficiency`, `Net ecosystem
  water use efficiency`, `Ecosystem radiation use efficiency`, and `Net ecosystem radiation use efficiency`.
- **Whole-surface vs. canopy-only conductance (`BERVO:0004350` vs. `BERVO:0002706`).**
  Penman-Monteith inversion of eddy covariance fluxes (`gsurf_*`) yields the bulk conductance of the
  entire land surface (canopy and soil/substrate combined), which is broader than vegetation-only
  `Canopy conductance` (`BERVO:0002706`). Both terms are restricted to molar-basis conductance
  (`mmol{H2O}.m-2.s-1`), matching `NewHourly.xls` / `NewDaily.xls` and `BERVO:0002706`'s convention
  that velocity-basis conductance (`m.s-1`) would be a separate term.
- **Reusing `Thickness of soil layer` (`BERVO:0000975`) and `Tree ring width` (`BERVO:0002443`).**
  In `Ancdecode.xls`, `SOIL_THICKNESS` ("Soil layer thickness", `m`, with `Depth` and `Horizon`
  parameters) denotes the thickness of an individual soil layer rather than the full profile
  (`SOIL_DEPTH` → `BERVO:0002037`), so it maps onto existing `Thickness of soil layer`
  (`BERVO:0000975`, broadened with `Parents = Soil variable` and `m|cm`) rather than minting a
  duplicate. `WOOD_INCR<n>` ("Wood radial increment", `mm`, reported per individual year over
  20–30 years) maps to `Tree ring width` (`BERVO:0002443`, `mm`), which defines the annual radial
  growth increment of stem wood.
- **Specification confirmations.** `NewHourly.xls` explicitly defines `Epot_viaRg` as "Potential
  evapotranspiration after Penman: Rn-G approximated by 0.85*Rg" (and all `EpotPT_*` columns as
  Priestley-Taylor), and `NewDaily.xls` explicitly specifies the diurnal windows `morning (9-11)`,
  `midday (11-13)`, `afternoon (13-15)`, and `midnight (11pm-1am)`.
- **Unmapped columns.** Time-coordinate columns (`Year`, `DoY`, `Time`, `DTIME`), quality and
  derivation flags (`*_fqc`, `*_fqcOK`, `*_qcOK`, `NEE_GPP_qc*`, `Epot_flag`, `gsurf_flag` →
  `BERVO:8000563` Quality control flag), linear-regression intercepts (`b_GPP_Ecov`, `b_NEE_Ecov`,
  `b_GPP_Rg`, `b_NEE_Rg`) and slope standard errors (`a_sig_*`), and descriptive BADM site/method
  text fields (`*_METHOD`, `ACKNOWLEDGEMENT`, `CITATION`, `URL*`, `DATA_COMMENT_*`, `LAND_OWN*`,
  `SITE_DESC*`, `UTC_OFFSET`) are left as dataset metadata, statistical parameters, or quality flags
  rather than separate BERVO variables, consistent with [Alignment with AmeriFlux](ameriflux-alignment.md).
