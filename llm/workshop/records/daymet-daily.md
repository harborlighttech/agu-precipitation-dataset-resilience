# Daymet V4 R1: Daily Surface Weather Data on a 1-km Grid for North America

Dataset in the workshop graph. Id `daymet-daily`. Short name: Daymet V4 R1; Daymet.

Daily estimates of surface weather, including precipitation, on a 1-km grid for North America, Hawaii and Puerto Rico.

- Kind: Gridded analysis interpolated from station observations
- Owner: ORNL DAAC
- Curator: Oak Ridge National Laboratory (ORNL DAAC archives it); Oak Ridge National Laboratory Distributed Active Archive Center (ORNL DAAC); ORNL / NASA EOSDIS; Archive and distribution
- Archive: NASA ORNL DAAC
- Provider: Oak Ridge National Laboratory (ORNL)
- Version: Version 4 R1
- Period of record: 1980 - 2025 (Puerto Rico: 1950 - 2025)
- Update status: Ongoing; a new year is added after each calendar year ends (2025 was published in May 2026, 2024 in late September 2025, both later than planned).
- Precipitation basis: Gauge-based (interpolated from GHCN-Daily stations)
- Coverage: North America
- Spatial resolution: 1 km; 1 km × 1 km
- Temporal resolution: Daily
- Notes: Daily gridded precipitation, temperature, shortwave radiation, vapor pressure, snow water equivalent and day length. Precipitation is interpolated from weather-station observations, mainly GHCN-Daily; for 2024 and 2025 the Canadian stations came straight from Environment and Climate Change Canada. Made by ORNL's Environmental Sciences Division and archived by NASA's ORNL DAAC in Earthdata Cloud. ORNL DAAC's THREDDS server was shut down in August 2025; use Earthdata Search, NASA's OPeNDAP, AppEEARS or the Single Pixel tool.
- DOI: https://doi.org/10.3334/ORNLDAAC/2129

## Scores

- R* (0–100, higher = more vulnerable): none. No scored assessment.
- UReDI priority (0–100, higher = higher priority): none. No scored assessment.

| Framework | Source | Scorer | Experience | Score | Tier | D | P | RRS | DIRS | Date |
|---|---|---|---|---|---|---|---|---|---|---|
| R* | Web-research suggestion | not a scorer |  | not scored (not counted) |  |  |  |  |  | 2026-12-15 |
| UReDI | Web-research suggestion | not a scorer |  | not scored (not counted) |  |  |  |  |  | 2026-12-15 |
| R* | R* Vulnerability Scoring page | Scorer A6E0 | never used | not scored |  |  |  |  |  | 2026-12-15 |

## What it depends on

- ORNL DAAC (`ornl-daac`, archive): maintained and distributed by, high. One of NASA's data centers: converts the output to netCDF, mosaics the tiles, publishes the DOI, and archives and distributes Daymet and its companion datasets.
- CoCoRaHS (`cocorahs`, dataset): contributing network, high. Volunteer observers, through GHCN-Daily, since 2000; all CoCoRaHS totals are moved back a day, since they are read in the morning.
- GHCN-Daily (`ghcn-daily`, dataset): direct input, high. The main input: daily precipitation and temperature from ground stations, in fixed snapshots: v3.27 for 1980–2019, v3.29 for 2020–2022, v3.31 for 2023, v3.32 for 2024 and v3.34 for 2025.
- DOE BER (`doe-ber`, organization): main funder, high. The Department of Energy's Office of Biological and Environmental Research pays for algorithm and processing development, through the E3SM and NGEE Tropics projects.
- NASA ESDIS (`nasa-esdis`, organization): main funder, high. NASA's Earth Science Data and Information System pays for Daymet's curation and distribution at the ORNL DAAC, and for current development.
- ORNL ESD (`ornl-esd`, organization): produces it, high. Oak Ridge National Laboratory's Environmental Sciences Division: Daymet is "a research product" of it; it develops the algorithm and runs the processing.
- Person 097A (`person-097a2e42`, person): team member, high
- Person 27C9 (`person-27c994de`, person): lead, high
- Person 6A85 (`person-6a85c8d5`, person): lead, high
- Daymet spatial interpolation and extrapolation (`daymet-interpolation`, processing step): processing method, high. Estimates whether each cell is wet, then the amount on wet days, weighting the selected stations with a truncated Gaussian kernel; estimates are capped at twice the day's largest station value.
- Daymet land-water mask (`daymet-land-water-mask`, dataset): supporting input, medium. Marks which grid cells are land, and so sets the dataset's area. Not a precipitation input.
- UT-Battelle (`ut-battelle`, organization): contractor, medium. Runs Oak Ridge National Laboratory for DOE (contract DE-AC05-00OR22725, now to March 2030). All of Daymet's named people are UT-Battelle employees, not federal staff; no other contractor was found.
- Person C492 (`person-c49273b5`, person): oversees the team, medium
- Leave-one-out cross-validation (`leave-one-out-cv`, processing step): evaluation method, medium. Each observation is withheld in turn and predicted from the others; the errors measure the model's performance and uncertainty, and are published each year.
- Daymet Single Pixel tool (`daymet-single-pixel`, organization): access service, low. The project site's own point-extraction tool and REST API, with its own data store and no login: V4 R1 through December 2025. In March 2025 a package maintainer reported that the Daymet API would be decommissioned;…
- NASA Earthdata (`nasa-earthdata`, organization): access service, low. The archive of record is the ORNL DAAC's collection in NASA's Earthdata Cloud (provider ORNL_CLOUD, AWS us-west-2); Earthdata Search, Hyrax OPeNDAP and AppEEARS serve it, with an Earthdata Login. AppEEARS lost Daymet…
- NASA Terrestrial Ecology (`nasa-te-program`, organization): smaller funding route, low. NASA's Daymet page names it as a funder, with DOE's BER; with ESDIS it pays for curation and distribution, and it paid for Version 3's development (2013–2015).

## What depends on it directly

- Daymet annual summaries (`daymet-annual`, dataset): built from it, high
- Daymet monthly summaries (`daymet-monthly`, dataset): built from it, high
- nClimGrid-Daily (`nclimgrid-daily`, dataset): validated against, medium

## Datasets downstream

2 dataset(s) depend on it directly or through a chain of high dependencies: Daymet annual summaries (`daymet-annual`), Daymet monthly summaries (`daymet-monthly`).
Leaving out paths through a processing step (the page's cascade view): 2.

Strengths are derived from the kind of relationship, not judged by a person. See https://harborlighttech.github.io/agu-precipitation-dataset-resilience/llm/workshop/interpret.md.
