# AORC: Analysis of Record for Calibration

Dataset in the workshop graph. Id `aorc`. Short name: AORC.

An hourly gridded record of eight near-surface variables (precipitation, 2-m temperature and specific humidity, surface pressure, downward shortwave and longwave radiation, and 10-m wind components) on a 30 arc-second (about 800 m) latitude-longitude grid, made by NOAA NWS OWP to calibrate and force hydrologic models such as the National Water Model. The CONUS domain ("superCONUS") includes the parts of Canada and Mexico that drain into the United States and runs from February 1979; an Alaska domain runs from 1981. Precipitation combines the best available input at each time and place (radar, gauge-radar analyses, satellite, model and reanalysis precipitation), bias-corrected to gauge-based monthly climatologies, with daily or multi-hourly inputs split into hours.

- Kind: Gridded merged hourly precipitation and near-surface weather analysis
- Owner: NOAA NWS Office of Water Prediction
- Curator: NOAA NWS Office of Water Prediction (producer; Greg Fall, OWP, first author of the version 1.1 description); Greg Fall; NOAA NWS Office of Water Prediction; Corresponding author of the version 1.1 paper; conceptualization, data curation, methodology, project administration (as ChatGPT gives it)
- Archive: NOAA NODD on AWS; NOAA NWS Office of Water Prediction (4-km RFC files and NWRFC 1-km files)
- Provider: NOAA National Weather Service, Office of Water Prediction (OWP)
- Version: 1.1
- Period of record: 1 Feb 1979 - Present
- Update status: Ongoing: OWP's server has files through October 2026 (posted 17 November 2026); the 1-km AWS copy runs to December 2025 and is added to about once a year.
- Precipitation basis: Merged: weather radar (NEXRAD) + rain gauges + satellite (CMORPH) + model and reanalysis precipitation, bias-corrected to gauge-based climatologies (PRISM)
- Coverage: CONUS
- Spatial resolution: 30 arc-seconds (1/120°, about 800 m); 4-km RFC subsets; 30 arc-seconds (1/120°, about 800 m); 4-km subsets by River Forecast Center
- Temporal resolution: Hourly (1-hour accumulations)
- Notes: An hourly, 30 arc-second (about 800 m) record of precipitation and seven other near-surface weather variables from NOAA's National Weather Service Office of Water Prediction (OWP), made to calibrate and drive hydrologic models such as the National Water Model. Precipitation is built from many inputs that change over the record: digitized radar before 1996, NEXRAD Stage II and Stage IV after, NLDAS-2, CFSR, GDAS and CMORPH, bias-corrected to gauge-based climatologies such as PRISM. It covers the contiguous United States and the parts of Canada and Mexico that drain into it, from February 1979.

Version 1.1 is current; version 1.0 was finished in November 2019. The dataset has no DOI; the version 1.1 paper is 10.1111/1752-1688.13143. The 1-km grid is public only as Zarr on AWS, which ends December 2025; OWP's own server has 4-km precipitation and temperature by River Forecast Center through October 2026. Alaska's 1-km grid is not public. The paper reports that the bias changes after 2015, when the climatological constraint is missing.
- DOI: https://doi.org/10.4211/hs.c738c05278a34bc9848dd14d61cffab9

## Scores

- R* (0–100, higher = more vulnerable): 39.5, 42.5. Median 41, tier Stabilize and mirror.
- UReDI priority (0–100, higher = higher priority): 14, 29. Median 21.5.

| Framework | Source | Scorer | Experience | Score | Tier | D | P | RRS | DIRS | Date |
|---|---|---|---|---|---|---|---|---|---|---|
| UReDI | Web-research suggestion | not a scorer |  | not scored (not counted) |  |  |  |  |  | 2026-12-15 |
| R* | R* Scoring Calculator | Scorer EA1E | light user | 42.5 | Stabilize & Mirror | 0 | 75 | 0 | 0 | 2026-12-15 |
| UReDI | UReDI Calculator | Scorer EA1E | light user | 14 | Low Priority |  |  |  |  | 2026-12-15 |
| R* | R* Scoring Calculator | Scorer 5E36 | heavy user | 39.5 | Monitor | 0 | 75 | 25 | 20 | 2026-12-15 |
| UReDI | UReDI Calculator | Scorer 5E36 | heavy user | 29 | Moderate Priority |  |  |  |  | 2026-12-15 |
| R* | R* Vulnerability Scoring page | Scorer A6E0 | never used | not scored |  |  |  |  |  | 2026-12-15 |

## What it depends on

- PRISM (`prism`, dataset): built from it, high. Its precipitation is bias-corrected to PRISM's 1981–2010 normals.
- Person 41E6 (`person-41e6a93c`, person): lead, high
- Person 5441 (`person-5441db45`, person): lead, high

## What depends on it directly

Nothing recorded.

## Datasets downstream

No dataset is recorded as depending on it.


Strengths are derived from the kind of relationship, not judged by a person. See https://harborlighttech.github.io/agu-precipitation-dataset-resilience/llm/workshop/interpret.md.
