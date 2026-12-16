# IMERG Late Run V07: Integrated Multi-satellitE Retrievals for GPM

Dataset in the workshop graph. Id `imerg-late-run`. Short name: IMERG Late V07; IMERG Late; GPM_3IMERGHHL.

A NASA Level-3 global precipitation dataset from the GPM mission, combining observations from many satellite instruments into gridded estimates. The Late Run is made for near-real-time use, with about 12–14 hours of latency.

- Kind: Gridded satellite-derived precipitation estimates
- Owner: NASA
- Curator: George J. Huffman (NASA GSFC); NASA Goddard Earth Sciences Data and Information Services Center (GES DISC); NASA/GSFC/SED/ESD/TISL/GESDISC; Dataset archive, curation and distribution; support through NASA Earthdata Support
- Archive: NASA GES DISC; NASA PPS
- Provider: NASA Goddard Space Flight Center
- Version: V07 (V07B; recent files are named V07C)
- Period of record: January 1998 - Present
- Update status: Ongoing; near real time, about 12–14 hours after observation.
- Precipitation basis: Satellite (passive microwave + IR); climatological gauge adjustment
- Coverage: Global
- Spatial resolution: 0.1°; 0.1° × 0.1°
- Temporal resolution: 30-minute (daily product also available)
- Notes: NASA Level-3 multi-satellite precipitation from the GPM mission (NASA and JAXA). The Late Run is for near-real-time use and uses a climatological gauge adjustment; the Final Run uses monthly gauge analyses, so the two are different products. Archived at NASA GES DISC and NASA PPS.
- DOI: https://doi.org/10.5067/GPM/IMERG/3B-HH-L/07

## Scores

- R* (0–100, higher = more vulnerable): 21, 38.5. Median 29.8, tier Monitor.
- UReDI priority (0–100, higher = higher priority): 19, 19. Median 19.

| Framework | Source | Scorer | Experience | Score | Tier | D | P | RRS | DIRS | Date |
|---|---|---|---|---|---|---|---|---|---|---|
| R* | Web-research suggestion | not a scorer |  | not scored (not counted) |  |  |  |  |  | 2026-12-15 |
| UReDI | Web-research suggestion | not a scorer |  | not scored (not counted) |  |  |  |  |  | 2026-12-15 |
| UReDI | UReDI Calculator | Scorer 5E36 | heavy user | not scored |  |  |  |  |  | 2026-12-14 |
| R* | R* Vulnerability Scoring page | Scorer F992 | expert | not scored |  | 0 | 25 |  | 60 | 2026-12-15 |
| UReDI | UReDI Calculator | Scorer F992 | expert | 19 | Low Priority |  |  |  |  | 2026-12-15 |
| UReDI | UReDI Calculator | Scorer 18DA | heavy user | not scored |  |  |  |  |  | 2026-12-14 |
| R* | R* Vulnerability Scoring page | Scorer A6E0 | expert, heavy user | 38.5 | Monitor | 0 | 65 | 35 | 60 | 2026-12-15 |
| UReDI | UReDI Calculator | Scorer 7DB2 |  | 19 | Low Priority |  |  |  |  | 2026-12-15 |
| R* | R* Scoring Calculator | Scorer 5CE4 |  | 21 | Monitor | 0 | 60 | 85 | 0 | 2026-12-14 |

## What it depends on

- PERSIANN-CDR (`persiann-cdr-daily`, dataset): built from it, high. IMERG V07's infrared step, PDIR, uses PERSIANN-CDR with WorldClim v2 to build its brightness temperature–rain rate curves.
- GPM microwave constellation (`passive-microwave-constellation`, observing system): observing system, high. The GPM constellation's passive-microwave imagers and sounders, calibrated to the GPM Core Observatory, are IMERG's main input (with infrared between overpasses).
- NASA Earth Science (`nasa-earth-science`, organization): main funder, high. No budget line names IMERG: it is paid for inside NASA's Earth Science budget, through GPM's extended-mission operations, the PMM science team and the Earth Science Data Systems that run GES DISC.
- NASA GES DISC (`nasa-ges-disc`, organization): maintained and distributed by, high. The long-term archive with the DOIs (GPM_3IMERGHHL and GPM_3IMERGDL, V07), its Earthdata Cloud copy on AWS (us-west-2) included.
- NASA GSFC (`nasa-gsfc`, organization): produces it, high. The IMERG team (George Huffman, Code 612) writes the algorithm and the ATBD.
- NASA PPS (`nasa-pps`, organization): maintained and distributed by, high. PPS's near-real-time servers serve the Late Run in HDF5 and GeoTIFF (registration required).
- Person 140B (`person-140b972e`, person): team member, high
- Person 8818 (`person-8818c2da`, person): team member, high
- Person 88A8 (`person-88a8c176`, person): team member, high
- Person 9B75 (`person-9b75d6c9`, person): team member, high
- Person A53F (`person-a53fded2`, person): team member, high
- Person EAB7 (`person-eab7b3d1`, person): team member, high
- Daily product (`imerg-late-daily`, processing step): processing method, high. GES DISC derives the daily file (GPM_3IMERGDL) as the mean of the day's valid half-hours times 24, no earlier than 14 hours after the UTC day closes.
- GMU CEOSR (`gmu-ceosr`, organization): contractor, medium. Its Microwave Remote Sensing group "develops job-control, archiving, and distribution software" for PPS and tests new IMERG versions, funded by NASA Goddard; Owen Kelley works on site at PPS. Its likely vehicle,…
- STC at NASA GSFC (`stc-gsfc`, organization): contractor, medium. Employs the IMERG team's three algorithm staff, Bolvin, Joyce and Nelkin, by their GSFC staff pages (SSAI in 2023, until Goddard's atmosphere support contract moved to STC). That the ATMOS contract (80GSFC26D0002, to…
- Person 77AD (`person-77ada486`, person): oversees the team, medium
- CPC merged IR (`cpc-merged-ir`, dataset): indirect input, low. NOAA CPC's merged 4-km geostationary infrared, IMERG's infrared after 6 February 2000.
- JAXA (`jaxa`, organization): smaller funding route, low. JAXA's share of GPM: the DPR's operations and about ¥100 million a year for GPM and PMM research.
- OPeNDAP, subsetters, Giovanni (`ges-disc-services`, organization): access service, low. GES DISC's OPeNDAP, its Harmony subsetters (netCDF-4 or GeoTIFF on request) and Giovanni, the only route to text output; Earthdata Login required.
- PMM Publisher API (`pmm-publisher-api`, organization): access service, low. Keeps the last 60 days.

## What depends on it directly

- CHIRPS v3 Daily (`chirps-v3-daily`, dataset): built from it, high
- Daily disaggregation (`chirps-daily-split`, processing step): direct input, high
- GPCP Daily V3.3 (`gpcp-daily`, dataset): built from it, high
- Daily IMERG at 0.5° (`gpcp-daily-imerg-avg`, processing step): secondary input, low
- Liquid-phase probability (`gpcp-daily-plp`, processing step): secondary input, low
- TOVS/AIRS calibrated to IMERG (`gpcp-daily-sounder-calibration`, processing step): secondary input, low

## Datasets downstream

2 dataset(s) depend on it directly or through a chain of high dependencies: CHIRPS v3 Daily (`chirps-v3-daily`), GPCP Daily V3.3 (`gpcp-daily`).
Leaving out paths through a processing step (the page's cascade view): 2.

Strengths are derived from the kind of relationship, not judged by a person. See https://harborlighttech.github.io/agu-precipitation-dataset-resilience/llm/workshop/interpret.md.
