# GPCC Monthly V2025: Global Precipitation Climatology Centre Monthly Analysis

Dataset in the workshop graph. Id `gpcc`. Short name: GPCC; GPCC Monthly V2025; GPCC Precipitation Analysis Monthly.

Monthly precipitation totals over global land on regular grids of 0.25°, 0.5°, 1° and 2.5°, from January 1891 to the present. They are interpolated from quality-controlled rain-gauge data from national meteorological and hydrological services in more than 190 countries, global and regional collections, research projects and the near-real-time SYNOP and CLIMAT reports. Version 2025 merges the former Full Data Monthly product with the Monitoring product and is extended by the latest month about two months later.

- Kind: Gridded rain-gauge precipitation analysis
- Owner: Deutscher Wetterdienst
- Curator: Global Precipitation Climatology Centre (GPCC) at Deutscher Wetterdienst (producer and archive; Markus Ziese, head of GPCC); NOAA PSL (netCDF copy); Global Precipitation Climatology Centre (GPCC); Deutscher Wetterdienst (DWD); Responsible data centre, operated under the auspices of the World Meteorological Organization (WMO); contact gpcc@dwd.de
- Archive: DWD Open Data (GPCC at Deutscher Wetterdienst); NOAA PSL (copy, 0.5° to 2.5°)
- Provider: Global Precipitation Climatology Centre (GPCC), operated by Deutscher Wetterdienst (DWD) under the auspices of the World Meteorological Organization (WMO)
- Version: Version 2025
- Period of record: January 1891 - Present
- Update status: Ongoing: extended by one month each month, about two months behind (September 2026 was posted on 30 November 2026); GPCC plans a full revision every three to four years.
- Precipitation basis: Gauge-based (quality-controlled rain-gauge reports from more than 190 countries, interpolated to a grid)
- Coverage: Global land
- Spatial resolution: 0.25°, 0.5°, 1.0° and 2.5°
- Temporal resolution: Monthly
- Notes: Monthly precipitation totals over global land from the Global Precipitation Climatology Centre, run by Germany's weather service (DWD) under the auspices of the World Meteorological Organization. It is made from rain-gauge reports gathered from national weather and hydrological services in more than 190 countries, global collections and the real-time SYNOP and CLIMAT exchange. Anomalies from GPCC's climatology are interpolated to a grid and added back to it. The files also give the number of gauges in each cell, an interpolation error and, from 1982, a gauge undercatch correction factor and the liquid and solid fractions.

Version 2025 (published December 2025) joins the former Full Data Monthly and Monitoring products, so unlike Full Data V2022 (1891–2020) it is extended every month. Each resolution has its own DOI: 10.5676/DWD_GPCC/MONTHLY_V2025_025 (0.25°, used here), 10.5676/DWD_GPCC/MONTHLY_V2025_050, 10.5676/DWD_GPCC/MONTHLY_V2025_100 and 10.5676/DWD_GPCC/MONTHLY_V2025_250. Early decades have few gauges: GPCC advises the precip_infill variable where no gauge lies within about 5°.
- DOI: https://doi.org/10.5676/DWD_GPCC/MONTHLY_V2025_025

## Scores

- R* (0–100, higher = more vulnerable): none. No scored assessment.
- UReDI priority (0–100, higher = higher priority): none. No scored assessment.

| Framework | Source | Scorer | Experience | Score | Tier | D | P | RRS | DIRS | Date |
|---|---|---|---|---|---|---|---|---|---|---|
| UReDI | Web-research suggestion | not a scorer |  | not scored (not counted) |  |  |  |  |  | 2026-12-15 |

## What it depends on

- Rain gauges (`rain-gauges`, instrument): instrument, high. The gauges behind GPCC's data, through which they reach CHELSA's normals; their types aren't given.

## What depends on it directly

- Gauge blending (Reynolds 1988) (`cmap-gauge-blending`, processing step): direct input, high
- PREC/L (`precl`, dataset): validated against, medium
- CHELSA v2.1 normals (`chelsa-v21`, dataset): indirect input, low
- GPCP V2.3 Monthly (`gpcp-monthly-v23`, dataset): indirect input, low
- GPCP V3.2 Monthly (`gpcp-monthly-v32`, dataset): indirect input, low
- GPCP V3.3 Monthly (`gpcp-monthly-v33`, dataset): indirect input, low
- IMERG V07 Final (`imerg-v07-final`, dataset): indirect input, low

## Datasets downstream

9 dataset(s) depend on it directly or through a chain of high dependencies: CHIRPS v3 Daily (`chirps-v3-daily`), CMAP (`cmap`), GPCP Daily V3.3 (`gpcp-daily`), GPCP V3.3 Monthly (`gpcp-monthly-v33`), GPCP V2.1 pentads (`gpcp-v21-pentad`), IMERG Late V07 (`imerg-late-run`), IMERG V07 Final (`imerg-v07-final`), MERRA-2 (`merra-2`), NARR Daily (`narr-daily`).
Leaving out paths through a processing step (the page's cascade view): 0.

Strengths are derived from the kind of relationship, not judged by a person. See https://harborlighttech.github.io/agu-precipitation-dataset-resilience/llm/workshop/interpret.md.
