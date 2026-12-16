# CoCoRaHS: Community Collaborative Rain, Hail and Snow Network

Dataset in the workshop graph. Id `cocorahs`. Short name: CoCoRaHS.

A volunteer-based, citizen-science precipitation network started in Colorado in 1998. Observers measure rainfall, snowfall, snow depth and hail at their homes with standard manual equipment. The network is housed at the Colorado Climate Center at Colorado State University, and its observations are used by NOAA, the National Weather Service, researchers and hydrologists.

- Kind: Station observations (point data, not gridded)
- Owner: CoCoRaHS
- Curator: CoCoRaHS headquarters, Colorado Climate Center (Colorado State University); CoCoRaHS headquarters; Colorado Climate Center, Colorado State University; Runs the network and its central database
- Archive: CoCoRaHS (Colorado State University); NOAA NCEI (copy in GHCN-Daily)
- Provider: CoCoRaHS, Colorado Climate Center, Colorado State University
- Period of record: 1998 - Present
- Update status: Ongoing; daily reports, entered through the day as volunteers submit them.
- Precipitation basis: Gauge-based (volunteer-read manual 4-inch gauges)
- Coverage: North America
- Spatial resolution: Station points (no fixed grid); Station points; variable and irregular
- Temporal resolution: Daily (plus event reports for hail and intense rain)
- Notes: Volunteer citizen-science network started in Colorado in 1998. About 28,000 observers read a standard 4-inch manual rain gauge at about 7 a.m. each day, and also report snowfall, snow depth and hail. Point observations, not gridded. The CoCoRaHS database is the archive of record; NOAA NCEI receives a daily stream into GHCN-Daily. No DOI or version number.

## Scores

- R* (0–100, higher = more vulnerable): 52. Median 52, tier Stabilize and mirror.
- UReDI priority (0–100, higher = higher priority): 38, 38. Median 38.

| Framework | Source | Scorer | Experience | Score | Tier | D | P | RRS | DIRS | Date |
|---|---|---|---|---|---|---|---|---|---|---|
| R* | Web-research suggestion | not a scorer |  | not scored (not counted) |  |  |  |  |  | 2026-12-15 |
| UReDI | Web-research suggestion | not a scorer |  | not scored (not counted) |  |  |  |  |  | 2026-12-15 |
| R* | R* Vulnerability Scoring page | Scorer 8C03 | never used | not scored |  | 75 | 75 |  |  | 2026-12-15 |
| R* | R* Vulnerability Scoring page | Scorer 6637 | expert, heavy user | not scored |  | 20 | 75 |  | 0 | 2026-12-15 |
| UReDI | UReDI Calculator | Scorer 8479 | expert | not scored |  |  |  |  |  | 2026-12-14 |
| R* | R* Vulnerability Scoring page | Scorer A6E0 | never used | not scored |  |  |  |  |  | 2026-12-15 |
| R* | R* Scoring Calculator | Scorer 4B10 | heavy user | 52 | Stabilize & Mirror | 20 | 75 | 0 | 15 | 2026-12-15 |
| UReDI | UReDI Calculator | Scorer 4B10 | heavy user | 38 | Moderate Priority |  |  |  |  | 2026-12-15 |
| UReDI | UReDI Calculator | Scorer 0896 | heavy user | 38 | Moderate Priority |  |  |  |  | 2026-12-15 |

## What it depends on

- Manual rain gauges (`manual-rain-gauge`, instrument): instrument, high. The NWS's 8-inch and 4-inch gauges at cooperative stations, and CoCoRaHS's 4-inch gauge.
- Colorado Climate Center (`colorado-climate-center`, organization): maintained and distributed by, high. CoCoRaHS headquarters, on CSU's Foothills Campus in Fort Collins, keeps the database of all reports (the archive of record) and serves it through cocorahs.org, the Export Manager, the Data Explorer and the maps.
- Donors (CSU giving drives) (`cocorahs-donors`, organization): main funder, high. Gifts through Colorado State University (since December 2007) were about a third of revenue in FY2020–FY2022. The 2024 drive raised $279,040 from 2,868 donors and the 2025 drive a record $351,517 from 3,081, "to help…
- NOAA Office of Education (`noaa-office-of-education`, organization): main funder, high. Environmental Literacy grants from October 2006 to September 2015, and later money for the Data Explorer. Since 2017 the network has run mostly on payments from data users and donations.
- NSF (`nsf`, organization): main funder, high. Paid for its growth: an education grant tied to the 2000 STEPS thunderstorm study, then awards 0229723 (2003–2006) and 1010888 (2010–2017). No NSF award has paid for running the network since 2017.
- Paying data users (`cocorahs-data-users`, organization): main funder, high. Payments from users of the data were the largest share of revenue: 52% in FY2020, 47% in FY2021 and $227,623 (38%) projected for FY2022. Only the PRISM Group is named among them; the others and the amounts since…
- Person 40AD (`person-40ad331c`, person): team member, high
- Person 6F2B (`person-6f2bee94`, person): team member, high
- Person 7E0D (`person-7e0dc3cc`, person): team member, high
- Person AC3D (`person-ac3d3c22`, person): team member, high
- Person CE2D (`person-ce2da3af`, person): team member, high
- QC tickets and observer follow-up (`cocorahs-qc-tickets`, processing step): quality control, high. Each questionable value is logged as a QC ticket and sent to the station's regional and state coordinators, who follow up with the observer to resolve it; an overflowing gauge's 11 or 12 inches without a comment…
- Solliance (`solliance`, organization): contractor, medium. An IT vendor that helps the single web developer run CoCoRaHS's systems, at $150 an hour (the 2021 IT roadmap, the only source that names it).
- Person 0A50 (`person-0a501b32`, person): oversees the team, medium
- CoCoRaHS Data Explorer (`cocorahs-data-explorer`, organization): access service, low. Version 1.0: station histories with counts of each kind of report. Data export is still on its roadmap. NOAA's Office of Education paid for it.
- CoCoRaHS Export Manager (`cocorahs-export-manager`, organization): access service, low. Bulk export of daily, multi-day, hail and significant-weather reports as XML, CSV or SHEF, by U.S. state and date, through a "Create Export Link" button; it has no Canada or Bahamas option and no API documentation.…
- CoCoRaHS View Data (`cocorahs-viewdata`, organization): access service, low. CoCoRaHS's own searchable list of every daily report, with station lists and summaries; live on 25 November 2026.
- CoCoRaHS maps (`cocorahs-maps`, organization): access service, low. The daily precipitation map (morning reports), drawn on OpenStreetMap and CARTO base tiles; in November 2026 HQ launched a new mapping system, MapHub. The archive's systems moved to Microsoft Azure by 2025.
- Colorado Ag. Experiment Station (`colorado-aes`, organization): smaller funding route, low. The Colorado Climate Center works "With the support of the Agricultural Experiment Station", which CoCoRaHS's sponsors page lists from 1998 to the present; no amount is published.
- NOAA NIDIS (`noaa-nidis`, organization): smaller funding route, low. Supported the network through the Intermountain West Drought Early Warning System in FY2020–FY2021 ("primarily Henry Reges"; the amount is not published), and supports its condition-monitoring reports, which Drought…
- National Mesonet Program (`national-mesonet-program`, organization): smaller funding route, low. NOAA-funded: 15% of revenue in FY2020 and $74,394 (12%) projected for FY2022. The program's contract was recompeted in 2026 (KBR prime, Synoptic Data lead subcontractor, from 1 September 2026); no published record…

## What depends on it directly

- Daymet V4 R1 (`daymet-daily`, dataset): contributing network, high
- GHCN-Daily (`ghcn-daily`, dataset): built from it, high
- Location screening (`ghcnd-location-screening`, processing step): direct input, high
- PRISM (`prism`, dataset): contributing network, high
- Station screening and checks (`prism-station-screening`, processing step): contributing network, high

## Datasets downstream

17 dataset(s) depend on it directly or through a chain of high dependencies: AORC (`aorc`), CHC station archive (`chc-station-archive`), CHIRPS v3 Daily (`chirps-v3-daily`), Daymet annual summaries (`daymet-annual`), Daymet V4 R1 (`daymet-daily`), Daymet monthly summaries (`daymet-monthly`), GHCN-Daily (`ghcn-daily`), GHCN-Monthly (GHCNm) (`ghcn-monthly`), GSN subset (`ghcnd-gsn-subset`), gridMET (`gridmet`), GSOM (`gsom`), HadGHCND (`hadghcnd`), nClimGrid-Daily area averages (`nclimgrid-area-averages`), nClimGrid-Daily (`nclimgrid-daily`), PRISM (`prism`), PRISM daily normals (`prism-norm91d`), USHCN (`ushcn`).
Leaving out paths through a processing step (the page's cascade view): 17.

Strengths are derived from the kind of relationship, not judged by a person. See https://harborlighttech.github.io/agu-precipitation-dataset-resilience/llm/workshop/interpret.md.
