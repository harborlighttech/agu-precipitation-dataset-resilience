# CHIRPS v3 Daily: Climate Hazards Center Infrared Precipitation with Stations

Dataset in the workshop graph. Id `chirps-v3-daily`. Short name: CHIRPS v3 Daily; CHIRPS; CHIRPS v3.

A quasi-global land rainfall dataset with two daily products: RNL (from 1981), which uses ERA5 to split 5-day totals into days, and SAT (from 1998), which uses IMERG Late.

- Kind: Gridded blended satellite and gauge precipitation
- Owner: UCSB Climate Hazards Center
- Curator: Climate Hazards Center, UC Santa Barbara; Climate Hazards Center (CHC); University of California, Santa Barbara; Producer and custodian
- Archive: UC Santa Barbara Climate Hazards Center (CHC)
- Provider: Climate Hazards Center (CHC), University of California, Santa Barbara
- Version: 3.0
- Period of record: RNL: January 1981 - Present; SAT: January 1998 - Present
- Update status: Ongoing; preliminary data (SAT only) about two days after each 5-day period, final data monthly (RNL and SAT).
- Precipitation basis: Blended: satellite infrared + gauges; daily values split using ERA5 or IMERG
- Coverage: Quasi-global
- Spatial resolution: 0.05° (about 5.5 km at the equator); 0.05° × 0.05°
- Temporal resolution: Daily (5-day, 10-day, monthly and longer also available)
- Notes: Blends satellite infrared rainfall estimates (GridSat-B1 for 1981-2000, NOAA CPC's merged infrared from 2000) with rain-gauge data. CHIRPS is basically a 5-day and monthly product: the daily values split 5-day totals using ERA5 (Daily RNL) or IMERG Late (Daily SAT), so use them with care for daily extremes. Preliminary daily data is SAT only, because ERA5 arrives too late. Version 3 replaced version 2, whose last month is December 2026.
- DOI: https://doi.org/10.15780/G2JQ0P

## Scores

- R* (0–100, higher = more vulnerable): 41.5. Median 41.5, tier Stabilize and mirror.
- UReDI priority (0–100, higher = higher priority): 38. Median 38.

| Framework | Source | Scorer | Experience | Score | Tier | D | P | RRS | DIRS | Date |
|---|---|---|---|---|---|---|---|---|---|---|
| R* | Web-research suggestion | not a scorer |  | not scored (not counted) |  |  |  |  |  | 2026-12-15 |
| UReDI | Web-research suggestion | not a scorer |  | not scored (not counted) |  |  |  |  |  | 2026-12-15 |
| R* | R* Vulnerability Scoring page | Scorer D8E1 | expert | 41.5 | Stabilize and mirror | 50 | 25 | 60 | 60 | 2026-12-15 |
| UReDI | UReDI Calculator | Scorer D8E1 | expert | 38 | Moderate Priority |  |  |  |  | 2026-12-15 |
| R* | R* Vulnerability Scoring page | Scorer A6E0 | never used | not scored |  |  |  |  |  | 2026-12-15 |

## What it depends on

- UCSB CHC (`ucsb-chc`, archive): maintained and distributed by, high. CHC's data server holds the Final RNL and SAT and the Preliminary SAT files, with the station lists and diagnostics; DOI 10.15780/G2JQ0P.
- GHCN-Daily (`ghcn-daily`, dataset): direct input, high. About 6,600 daily stations, used in the Preliminary and Final products.
- IMERG Late V07 (`imerg-late-run`, dataset): built from it, high. CHIRPS v3's SAT daily product is split from each pentad by the days of IMERG Late V07.
- FEWS NET (`fews-net`, organization): main funder, high. Named with USGS as the funding without which CHPclim v2 and CHIRPS3 "would have been impossible"; CHIRPS is FEWS NET's standard precipitation dataset.
- USGS EROS (`usgs-eros`, organization): main funder, high. USGS cooperative agreement G24AC00087 (2024–2029) funded CHPclim v2 and CHIRPS3; USGS EROS collaborates and serves the pentadal and monthly files.
- Person 13F9 (`person-13f92989`, person): team member, high
- Person 261B (`person-261bd5c7`, person): team member, high
- Person 2DD0 (`person-2dd0c839`, person): team member, high
- Person 2EAF (`person-2eafb832`, person): team member, high
- Person 800A (`person-800a2046`, person): team member, high
- Person 8D45 (`person-8d45943d`, person): team member, high
- Person A094 (`person-a094469b`, person): team member, high
- Person B058 (`person-b0583ccd`, person): lead, high
- Person D112 (`person-d112986b`, person): team member, high
- Person D8DA (`person-d8da4f84`, person): team member, high
- Person E048 (`person-e048b23e`, person): team member, high
- Daily disaggregation (`chirps-daily-split`, processing step): processing method, high. Each day's value is its share of the ERA5 (RNL) or IMERG Late (SAT) pentad total times the CHIRPS pentad total; where ERA5 or IMERG is dry but CHIRPS isn't, the total is spread evenly over the days. The daily files…
- Person 11D5 (`person-11d5c724`, person): oversees the team, medium
- Climate Engine (`climate-engine`, organization): access service, low. Climate Engine's SAT page (1998 to the present) serves Earth Engine's DAILY_SAT collection, with no sign of a copy of its own; its menu also lists RNL.
- NASA MEaSUREs (U. Arizona) (`nasa-measures-gpcp`, organization): smaller funding route, low. A NASA MEaSUREs grant led by the University of Arizona helped enhance the CHC station archive.
- UCAR EMNP (`ucar-emnp`, organization): smaller funding route, low. UCAR's Enhancing Meteorological Networks Partnership helped enhance the CHC station archive.

## What depends on it directly

Nothing recorded.

## Datasets downstream

No dataset is recorded as depending on it.


Strengths are derived from the kind of relationship, not judged by a person. See https://harborlighttech.github.io/agu-precipitation-dataset-resilience/llm/workshop/interpret.md.
