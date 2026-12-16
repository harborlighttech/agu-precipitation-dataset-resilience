# USCRN Daily: U.S. Climate Reference Network Daily Products

Dataset in the workshop graph. Id `uscrn-daily`. Short name: USCRN; USCRN Daily; USCRN Daily01; CRN.

Daily values from NOAA's U.S. Climate Reference Network, stations built to give long-term, consistent observations of temperature and precipitation for monitoring climate change. Each station has one text file a year, computed from its 5-minute and hourly data over the local standard-time day. NOAA's Atmospheric Turbulence and Diffusion Division (ATDD) runs the stations; NOAA NCEI processes, archives and serves the data.

- Kind: Station observations (point data, not gridded)
- Owner: NOAA
- Curator: Howard Diamond (NOAA ARL), USCRN Program Manager; NOAA National Centers for Environmental Information (NCEI); NOAA NCEI; Data archive, curation and distribution
- Archive: NOAA NCEI
- Provider: NOAA National Centers for Environmental Information (NCEI)
- Version: Data version 2.1.1 (file format 03)
- Period of record: November 2000 - Present
- Update status: Ongoing; updated daily.
- Precipitation basis: Gauge-based (Geonor T-200B weighing gauges)
- Coverage: CONUS
- Spatial resolution: Station points (no fixed grid); Station points; spacing varies geographically
- Temporal resolution: Daily (5-minute, hourly and monthly products also available)
- Notes: Reference-quality climate network: 141 stations (114 in the contiguous U.S., 25 in Alaska, 2 in Hawaii), run by NOAA's Atmospheric Turbulence and Diffusion Division (ATDD). Precipitation comes from a Geonor T-200B weighing gauge with three sensors, read every 5 minutes and summed into daily values; a tipping-bucket gauge is for comparison only. The daily files also hold temperature, humidity, solar radiation and soil values. Archived and served by NOAA NCEI.
- DOI: https://doi.org/10.7289/V5H13007

## Scores

- R* (0–100, higher = more vulnerable): 57. Median 57, tier Stabilize and mirror.
- UReDI priority (0–100, higher = higher priority): 29. Median 29.

| Framework | Source | Scorer | Experience | Score | Tier | D | P | RRS | DIRS | Date |
|---|---|---|---|---|---|---|---|---|---|---|
| R* | Web-research suggestion | not a scorer |  | not scored (not counted) |  |  |  |  |  | 2026-12-15 |
| UReDI | Web-research suggestion | not a scorer |  | not scored (not counted) |  |  |  |  |  | 2026-12-15 |
| R* | R* Vulnerability Scoring page | Scorer A6E0 | never used | not scored |  |  |  |  |  | 2026-12-15 |
| R* | R* Scoring Calculator | Scorer 4B10 | heavy user | 57 | Stabilize & Mirror | 55 | 35 | 0 | 45 | 2026-12-15 |
| UReDI | UReDI Calculator | Scorer 4B10 | heavy user | 29 | Moderate Priority |  |  |  |  | 2026-12-15 |

## What it depends on

- NOAA NCEI (`noaa-ncei`, archive): maintained and distributed by, high. The archive of record: the daily01 files on NCEI's server, with weekly snapshots of the whole set, under DOI 10.7289/V5H13007 (all USCRN products).
- Weighing precipitation gauges (`weighing-gauge`, instrument): instrument, high. ASOS's All-Weather Precipitation Accumulation Gauge (AWPAG, made by Ott), at NWS-sponsored sites; the Geonor gauges of the U.S. Climate Reference Network; and at some Cooperative Observer stations the Fischer-Porter…
- NOAA ARL ATDD (`noaa-arl-atdd`, organization): produces it, high. Designed, built and maintains the stations, calibrates the sensors and makes the yearly site visits, in Oak Ridge, Tennessee.
- NOAA NESDIS (`noaa-nesdis`, organization): main funder, high. Pays for ingest, QC, archive and daily01 through NCEI's line; USCRN isn't broken out.
- NOAA OAR (`noaa-oar`, organization): main funder, high. Pays for station operations at ARL/ATDD and the field team, from its climate data line; no USCRN-specific amount is published.
- Person 061B (`person-061be03a`, person): team member, high
- Person 1225 (`person-1225ec59`, person): team member, high
- Person 4DD2 (`person-4dd2e3ac`, person): team member, high
- Person 6FFF (`person-6fff2459`, person): team member, high
- Person 9FF4 (`person-9ff40882`, person): team member, high
- Person BCFC (`person-bcfcfb74`, person): team member, high
- Person C250 (`person-c2505b75`, person): team member, high
- Person D44E (`person-d44edab1`, person): team member, high
- Person E44D (`person-e44d539c`, person): team member, high
- Daily totals (24-hour LST day) (`uscrn-daily-aggregation`, processing step): processing method, high. `P_DAILY_CALC` is the total over the station's 24-hour local-standard-time day; it has no flag, and a value built from flagged data is reported as missing (−9999). No public document gives the exact rule for missing…
- ORAU (`orau`, organization): contractor, medium. Staffed ATDD's field team (eight technicians and engineers) until 2025, when the team was relisted as cooperative-institute staff; ORAU says it is still involved.
- Person C95A (`person-c95a43cd`, person): oversees the team, medium
- CISESS (`cisess`, organization): cooperative institute, low. Its NC State scientists run USCRN's quality-assurance and soil-moisture tasks; Ronald Leeper, who developed the weighted-average precipitation algorithm with NCEI, is one of them. Since 2025 the field team is listed…
- NCEI USCRN portal (`uscrn-portal`, organization): access service, low. NCEI's USCRN pages: the front end to the daily01 files, with the products, documentation, station lists and contacts. It kept serving its normal page during the October–November 2025 shutdown, when NCEI's home page…

## What depends on it directly

- GHCN-Daily (`ghcn-daily`, dataset): built from it, high
- Location screening (`ghcnd-location-screening`, processing step): direct input, high
- Station screening and checks (`prism-station-screening`, processing step): contributing network, high

## Datasets downstream

17 dataset(s) depend on it directly or through a chain of high dependencies: AORC (`aorc`), CHC station archive (`chc-station-archive`), CHIRPS v3 Daily (`chirps-v3-daily`), Daymet annual summaries (`daymet-annual`), Daymet V4 R1 (`daymet-daily`), Daymet monthly summaries (`daymet-monthly`), GHCN-Daily (`ghcn-daily`), GHCN-Monthly (GHCNm) (`ghcn-monthly`), GSN subset (`ghcnd-gsn-subset`), gridMET (`gridmet`), GSOM (`gsom`), HadGHCND (`hadghcnd`), nClimGrid-Daily area averages (`nclimgrid-area-averages`), nClimGrid-Daily (`nclimgrid-daily`), PRISM (`prism`), PRISM daily normals (`prism-norm91d`), USHCN (`ushcn`).
Leaving out paths through a processing step (the page's cascade view): 17.

Strengths are derived from the kind of relationship, not judged by a person. See https://harborlighttech.github.io/agu-precipitation-dataset-resilience/llm/workshop/interpret.md.
