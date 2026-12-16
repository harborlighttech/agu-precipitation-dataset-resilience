# PRISM: Parameter-elevation Regressions on Independent Slopes Model

Dataset in the workshop graph. Id `prism`. Short name: PRISM.

Gridded precipitation and temperature estimates for the contiguous United States, made from weather-station observations and other data. This entry covers precipitation (ppt), mainly the all-networks (AN) dataset.

- Kind: Gridded analysis of station observations, with radar
- Owner: PRISM Group, Oregon State University
- Curator: PRISM Group (named PRISM Climate Group until 2025), NACSE, Oregon State University; PRISM Group (named PRISM Climate Group until 2025); NACSE, Oregon State University; Producer and curator
- Archive: PRISM Climate Group, Oregon State University; NSF NCAR GDEX (copy)
- Provider: PRISM Group (named PRISM Climate Group until 2025), part of the Northwest Alliance for Computational Science and Engineering (NACSE) in Oregon State University's College of Engineering
- Period of record: Daily: January 1981 - Present; monthly: 1895 - Present
- Update status: Ongoing; a first daily grid about a day after the day ends. Each grid is remade up to 8 times (daily) or 7 times (monthly) over six months, each release overwriting the last.
- Precipitation basis: Gauge-based (interpolated from about 40 station networks), with NWS Stage IV radar east of the Rockies from 2002
- Coverage: CONUS
- Spatial resolution: 800 m and 4 km; 800 m (30 arc-seconds) and 4 km (2.5 arc-minutes)
- Temporal resolution: Daily, monthly and annual
- Notes: Gridded precipitation (ppt) interpolated from roughly 40 station networks, led by CoCoRaHS and NWS COOP, using PRISM's own 30-year normals as the first guess. The all-networks (AN) version also blends NWS Stage IV radar east of the Rocky Mountains from 2002. Daily totals run from 12:00 to 12:00 UTC. The 800 m grids have been free since March 2025. The DOI is for NCAR GDEX's copy, which holds only the daily grids for 1981-2024 and is not updated.
- DOI: https://doi.org/10.5065/MHPX-GW20

## Scores

- R* (0–100, higher = more vulnerable): 42.5. Median 42.5, tier Stabilize and mirror.
- UReDI priority (0–100, higher = higher priority): 29. Median 29.

| Framework | Source | Scorer | Experience | Score | Tier | D | P | RRS | DIRS | Date |
|---|---|---|---|---|---|---|---|---|---|---|
| R* | Web-research suggestion | not a scorer |  | not scored (not counted) |  |  |  |  | 70 | 2026-12-15 |
| UReDI | Web-research suggestion | not a scorer |  | not scored (not counted) |  |  |  |  |  | 2026-12-15 |
| R* | R* Vulnerability Scoring page | Scorer A6E0 | never used | not scored |  | 75 |  |  | 70 | 2026-12-15 |
| R* | R* Scoring Calculator | Scorer 4B10 | expert | 42.5 | Stabilize & Mirror | 20 | 60 | 40 | 45 | 2026-12-14 |
| UReDI | UReDI Calculator | Scorer 4B10 | expert | 29 | Moderate Priority |  |  |  |  | 2026-12-15 |

## What it depends on

- PRISM Group (OSU) (`prism-group`, archive): maintained and distributed by, high. OSU's FTP site, data directory and the services.nacse.org web service hold the only current, complete copy; each grid is remade up to eight times (daily) or seven (monthly) over six months, each release overwriting…
- ASOS (`asos`, dataset): contributing network, high. PRISM's network ASOS/ISH (ASOS, related networks such as AWOS, and the Integrated Surface Hourly network): precipitation used in May to September only, because of its poor snowfall instruments; 44 stations on 1 July…
- CoCoRaHS (`cocorahs`, dataset): contributing network, high. The largest network, over 10,000 reports a day (14,143 stations on 1 July 2026, 53.5% of the total), taken in daily from CoCoRaHS itself.
- GHCN-Daily (`ghcn-daily`, dataset): direct input, high. PRISM reads the NWS COOP stations (about 4,000 daily observations), the Weather Bureau–Army–Navy (WBAN) stations and the Canadian and Mexican stations from NCEI's GHCN-Daily. Stations with no reported observation…
- USDA RMA (`usda-rma`, organization): main funder, high. Has paid for almost all of the group's work since 2010.
- Person 41BA (`person-41ba36cb`, person): team member, high
- Person 586B (`person-586bc46e`, person): team member, high
- Person 889B (`person-889b99ee`, person): team member, high
- Person 8F33 (`person-8f33b000`, person): team member, high
- Person B379 (`person-b379a149`, person): team member, high
- Person B95D (`person-b95d49e2`, person): team member, high
- Person BA58 (`person-ba58b618`, person): team member, high
- Daily–monthly consistency (`prism-daily-monthly`, processing step): processing method, high. At the end of each month the daily and monthly grids are made equal: in the western mountains the daily grids are scaled to the monthly CAI grid (wet days added where needed); elsewhere the monthly grid is the sum of…
- NACSE web service (`nacse-web-service`, organization): access service, low. NACSE's web service delivers the daily grids from 1981 and the monthly from 1895, at 800 m and 4 km, from the group's own data. It became the one consolidated web service on 1 October 2025.

## What depends on it directly

- AORC (`aorc`, dataset): built from it, high
- PRISM daily normals (`prism-norm91d`, dataset): built from it, high
- gridMET (`gridmet`, dataset): built from it, high
- nClimGrid-Daily (`nclimgrid-daily`, dataset): validated against, medium
- CPC CONUS gauge analysis (1/8°) (`cpc-conus-gauge-narr`, dataset): indirect input, low
- NARR Daily (`narr-daily`, dataset): indirect input, low

## Datasets downstream

3 dataset(s) depend on it directly or through a chain of high dependencies: AORC (`aorc`), gridMET (`gridmet`), PRISM daily normals (`prism-norm91d`).
Leaving out paths through a processing step (the page's cascade view): 3.

Strengths are derived from the kind of relationship, not judged by a person. See https://harborlighttech.github.io/agu-precipitation-dataset-resilience/llm/workshop/interpret.md.
