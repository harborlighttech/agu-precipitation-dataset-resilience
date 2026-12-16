# CPC Unified: Gauge-Based Analysis of Global Daily Precipitation

Dataset in the workshop graph. Id `cpc-unified`. Short name: CPC Unified.

A daily analysis of precipitation over global land, made from rain-gauge reports by NOAA's Climate Prediction Center and distributed by NOAA's Physical Sciences Laboratory.

- Kind: Gridded gauge analysis
- Owner: NOAA CPC
- Curator: NOAA CPC (producer); NOAA PSL (distributor); NOAA Climate Prediction Center (CPC); NOAA NWS NCEP; Producer; makes and serves the original files
- Archive: NOAA PSL; NOAA CPC
- Provider: NOAA Climate Prediction Center (CPC)
- Version: V1.0
- Period of record: January 1979 - Present
- Update status: Ongoing; updated daily.
- Precipitation basis: Gauge-based (optimal interpolation of station reports)
- Coverage: Global land
- Spatial resolution: 0.5°; 0.5° × 0.5°
- Temporal resolution: Daily
- Notes: Daily land precipitation interpolated from rain-gauge reports, with an adjustment for terrain. It has two parts, both labelled V1.0: 1979-2005 (more than 30,000 gauges) and 2006 to the present (real time, about 17,000 gauges). CPC's own files also give the number of gauges in each grid box; PSL's netCDF copy has the precipitation only. Recent values can be revised as more reports arrive. No dataset DOI.

## Scores

- R* (0–100, higher = more vulnerable): 27, 27. Median 27, tier Monitor.
- UReDI priority (0–100, higher = higher priority): 19, 19. Median 19.

| Framework | Source | Scorer | Experience | Score | Tier | D | P | RRS | DIRS | Date |
|---|---|---|---|---|---|---|---|---|---|---|
| R* | Web-research suggestion | not a scorer |  | not scored (not counted) |  |  |  |  |  | 2026-12-15 |
| UReDI | Web-research suggestion | not a scorer |  | not scored (not counted) |  |  |  |  |  | 2026-12-15 |
| R* | R* Vulnerability Scoring page | Scorer CBC4 | expert | 27 | Monitor | 20 | 0 | 35 | 60 | 2026-12-15 |
| R* | R* Scoring Calculator | Scorer CBC4 | expert | 27 | Monitor | 20 | 0 | 35 | 60 | 2026-12-15 |
| UReDI | UReDI Calculator | Scorer CBC4 | expert | 19 | Low Priority |  |  |  |  | 2026-12-15 |
| R* | R* Vulnerability Scoring page | Scorer A5AF | expert | not scored |  |  |  | 35 | 60 | 2026-12-15 |
| UReDI | UReDI Calculator | Scorer A5AF | expert | 19 | Low Priority |  |  |  |  | 2026-12-15 |
| R* | R* Vulnerability Scoring page | Scorer A6E0 | never used | not scored |  |  |  |  |  | 2026-12-15 |

## What it depends on

- NOAA CPC (`noaa-cpc`, archive): maintained and distributed by, high. CPC's own server holds the only full record with the gauge counts: 1979–2005 (the retrospective version) and 2006 to the present (real time), both V1.0.
- NOAA NWS (`noaa-nws`, organization): main funder, high. NWS's "Analyze, Forecast and Support" line ($589.5 million enacted in FY2023 and FY2024) supports seven NCEP centers, CPC among them; CPC's share and the dataset's aren't published. CPC is being merged into the…
- Person 0200 (`person-0200f8ed`, person): team member, high
- Person 1993 (`person-1993b3e5`, person): team member, high
- Person 2FE2 (`person-2fe2135c`, person): team member, high
- Person 5326 (`person-53263620`, person): team member, high
- Person 6904 (`person-69041129`, person): team member, high
- Averaging to 0.5° boxes (`cpc-box-averaging`, processing step): processing method, high. The analysis is made on a 0.125° grid of points over global land; each 0.125° box is the mean of its corner points, and the boxes are averaged, weighted by area, into 0.25° and 0.5° boxes without smoothing. Each 0.5°…
- NOAA OAR (`noaa-oar`, organization): smaller funding route, low. OAR's "Climate Laboratories & Cooperative Institutes" line pays for PSL, which serves the netCDF copy; the FY2026 and FY2027 budget requests proposed closing PSL, which Congress hasn't adopted.

## What depends on it directly

- CMORPH-CDR (`cmorph-cdr`, dataset): built from it, high
- FROGS (`frogs`, dataset): built from it, high
- Land PDF matching to gauges (`cmorph-land-bias-correction`, processing step): direct input, high
- MERRA-2 (`merra-2`, dataset): direct input, high
- Precipitation correction (`merra2-precip-correction`, processing step): direct input, high
- PERSIANN-CDR (`persiann-cdr-daily`, dataset): validated against, medium

## Datasets downstream

8 dataset(s) depend on it directly or through a chain of high dependencies: CHIRPS v3 Daily (`chirps-v3-daily`), CMORPH-CDR (`cmorph-cdr`), FROGS (`frogs`), GPCP Daily V3.3 (`gpcp-daily`), GPCP V3.3 Monthly (`gpcp-monthly-v33`), IMERG Late V07 (`imerg-late-run`), IMERG V07 Final (`imerg-v07-final`), MERRA-2 (`merra-2`).
Leaving out paths through a processing step (the page's cascade view): 6.

Strengths are derived from the kind of relationship, not judged by a person. See https://harborlighttech.github.io/agu-precipitation-dataset-resilience/llm/workshop/interpret.md.
