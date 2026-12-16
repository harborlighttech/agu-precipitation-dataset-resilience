# GV-MRMS: GPM Ground Validation MRMS Reanalysis for Satellite Validation

Dataset in the workshop graph. Id `gv-mrms`. Short name: GV-MRMS; gpmmrms; GPM GV MRMS.

Precipitation rate and type estimates, a radar quality index and hourly radar-gauge correction factors on a 0.01° grid over the contiguous United States (20–55°N, 130–60°W), from 2 March 2014 to 30 October 2018. They come from NOAA's MRMS system (WSR-88D radars, RAP model analyses and gauges), with extra processing for satellite validation; GHRC says they are "not standard MRMS". Level 2 files are 2-minute gauge-corrected rates at the times of satellite overpasses, named with the satellite's orbit number; Level 3 files are 30-minute gauge-corrected totals and precipitation-type proportions. The rates are gauge-corrected for rain and radar-only for snow.

- Kind: Gridded merged radar and gauge precipitation reanalysis for satellite validation (Level 2 overpass snapshots and Level 3 30-minute products)
- Curator: Pierre-Emmanuel Kirstetter (University of Oklahoma / NOAA NSSL, principal investigator, with Jonathan J. Gourley and Walter A. Petersen); NASA GHRC DAAC archives and publishes it; Pierre-Emmanuel Kirstetter; University of Oklahoma / NOAA National Severe Storms Laboratory; Principal investigator
- Archive: NASA GHRC DAAC
- Provider: NASA Global Hydrometeorology Resource Center DAAC (GHRC, Marshall Space Flight Center) archives and publishes it; made from NOAA's MRMS system by Pierre-Emmanuel Kirstetter and colleagues (University of Oklahoma, NOAA NSSL, NASA)
- Version: V1
- Period of record: 2 Mar 2014 - 30 Oct 2018
- Update status: Ended: Version 1 at GHRC is complete (March 2014 to October 2018). NASA's later GV-MRMS processing at Wallops, open only to PMM science team members, has been paused since 21 April 2026.
- Precipitation basis: Merged: weather radar (NEXRAD and Canadian radars) + rain gauges, from NOAA's MRMS, reprocessed by NASA GPM GV to check satellite estimates
- Coverage: CONUS
- Spatial resolution: 0.01° (about 1 km); 0.01° × 0.01° (about 1 km)
- Temporal resolution: 2-minute precipitation rates at satellite overpass times (Level 2); 30-minute products (Level 3, at GHRC only from 30 November 2017); hourly gauge correction factors
- Notes: Precipitation rate, precipitation type, radar quality and gauge correction grids for the contiguous United States, made by NASA's GPM Ground Validation program from NOAA's Multi-Radar Multi-Sensor (MRMS) system to check satellite precipitation estimates. The Level 2 files are 2-minute snapshots around the overpasses of GPM, TRMM and other satellites; the Level 3 files are 30-minute totals. The files are gzip-compressed text grids at 0.01°.

Version 1, DOI 10.5067/GPMGV/MRMS/DATA101, covers 2 March 2014 to 30 October 2018 and is complete; GHRC's 30-minute files start only on 30 November 2017. It is not the operational MRMS MultiSensor QPE: that is NOAA's hourly GRIB2 product, from October 2020 and still running, while GV-MRMS was reprocessed with extra quality control for satellite validation and stops in 2018. Download needs a free NASA Earthdata login.
- DOI: https://doi.org/10.5067/GPMGV/MRMS/DATA101

## Scores

- R* (0–100, higher = more vulnerable): 19. Median 19, tier Monitor.
- UReDI priority (0–100, higher = higher priority): none. No scored assessment.

| Framework | Source | Scorer | Experience | Score | Tier | D | P | RRS | DIRS | Date |
|---|---|---|---|---|---|---|---|---|---|---|
| UReDI | Web-research suggestion | not a scorer |  | not scored (not counted) |  |  |  |  |  | 2026-12-15 |
| R* | R* Scoring Calculator | Scorer 62F9 | expert | 19 | Monitor | 0 | 50 | 100 | 40 | 2026-12-14 |
| R* | R* Vulnerability Scoring page | Scorer F992 | heavy user | not scored |  | 20 | 75 |  | 20 | 2026-12-14 |
| UReDI | UReDI Calculator | Scorer F992 | heavy user | not scored |  |  |  |  |  | 2026-12-15 |
| R* | R* Vulnerability Scoring page | Scorer A6E0 | never used | not scored |  |  |  |  |  | 2026-12-15 |

## What it depends on

- Person 1CD5 (`person-1cd5e7a8`, person): lead, high
- Person 20BF (`person-20bf257f`, person): lead, high

## What depends on it directly

Nothing recorded.

## Datasets downstream

No dataset is recorded as depending on it.


Strengths are derived from the kind of relationship, not judged by a person. See https://harborlighttech.github.io/agu-precipitation-dataset-resilience/llm/workshop/interpret.md.
