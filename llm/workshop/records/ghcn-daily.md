# GHCN-D: Global Historical Climatology Network Daily

Dataset in the workshop graph. Id `ghcn-daily`. Short name: GHCN-Daily; GHCN-D; GHCNd.

A NOAA-maintained global collection of historical and near-real-time daily weather observations from land-based stations. It merges records from more than 25 source networks and national weather services, and NCEI's automated quality checks flag suspect values.

- Kind: Station observations (point data, not gridded)
- Owner: NOAA NCEI
- Curator: NOAA NCEI GHCNd Operations Team; GHCNd Operations Team; NOAA/NESDIS/NCEI; Dataset curator / operational manager
- Archive: NOAA NCEI
- Provider: NOAA
- Version: Version 3
- Period of record: January 1880 - Present
- Update status: Ongoing; updated daily, with the full dataset rebuilt about each weekend.
- Precipitation basis: Gauge-based
- Coverage: Global land
- Spatial resolution: Station points (no fixed grid); Station points; variable and irregular
- Temporal resolution: Daily
- Notes: Point observations from more than 100,000 land stations in 180 countries and territories, compiled from more than 25 source networks. Not a gridded product, and not homogenized for changes in instruments or observing practice.
- DOI: https://doi.org/10.7289/V5D21VHZ

## Scores

- R* (0–100, higher = more vulnerable): 24.5, 38. Median 31.3, tier Monitor.
- UReDI priority (0–100, higher = higher priority): 29, 38. Median 33.5.

| Framework | Source | Scorer | Experience | Score | Tier | D | P | RRS | DIRS | Date |
|---|---|---|---|---|---|---|---|---|---|---|
| R* | Web-research suggestion | not a scorer |  | not scored (not counted) |  |  |  |  |  | 2026-12-15 |
| UReDI | Web-research suggestion | not a scorer |  | not scored (not counted) |  |  |  |  |  | 2026-12-15 |
| R* | R* Scoring Calculator | Scorer FA88 | light user | 38 | Monitor | 30 | 50 | 45 | 0 | 2026-12-15 |
| UReDI | UReDI Calculator | Scorer FA88 | light user | 38 | Moderate Priority |  |  |  |  | 2026-12-15 |
| R* | R* Vulnerability Scoring page | Scorer A6E0 | never used | not scored |  | 100 | 35 | 35 |  | 2026-12-15 |
| R* | R* Scoring Calculator | Scorer 4B10 | heavy user | 24.5 | Monitor | 0 | 0 | 0 | 45 | 2026-12-15 |
| UReDI | UReDI Calculator | Scorer 4B10 | heavy user | 29 | Moderate Priority |  |  |  |  | 2026-12-15 |

## What it depends on

- NOAA NCEI (`noaa-ncei`, archive): maintained and distributed by, high. Keeps GHCN-Daily: daily updates within a day or two at many thousands of stations, a full rebuild from every source each week, and every version archived with its processing code.
- ASOS (`asos`, dataset): built from it, high. GHCN-Daily's U.S. first-order stations take ASOS's daily values (its flags `A`, `B`, `M` and `W`) and run its own automated quality checks on them.
- CoCoRaHS (`cocorahs`, dataset): built from it, high. All CoCoRaHS reports since 1998 are streamed to NCEI; stations with at least 100 values of an element enter GHCN-Daily (source flag `N`), updated daily, with new stations added about once a month. There the values go…
- USCRN (`uscrn-daily`, dataset): built from it, high. GHCN-Daily takes in USCRN's daily precipitation and temperature from the NCEI Reference Network Database (source flag `R`), second in its priority order; not daily01's other fields.
- COOP (`coop`, observing network): contributing network, high. The NWS Cooperative Observer Program, in the contiguous U.S., Hawaii and Puerto Rico, through GHCN-Daily.
- Mexico's SMN stations (`mexico-smn-stations`, observing network): contributing network, high. Mexico's national weather service (SMN, part of CONAGUA) stations, through GHCN-Daily; their records there have dropped sharply in recent years.
- RAWS (`raws`, observing network): contributing network, high. The Remote Automatic Weather Stations of the land-management agencies, 1983 to the present: temperature only. Their precipitation isn't used, because their unheated gauges are unreliable below freezing.
- SNOTEL (`snotel`, observing network): contributing network, high. The NRCS's snow-monitoring sites in the western U.S., through GHCN-Daily.
- GHCNd Operations Team (`ghcnd-operations-team`, organization): team member, high. The contact NOAA's metadata names; its mailbox is ncdc.ghcnd@noaa.gov.
- NOAA NESDIS (`noaa-nesdis`, organization): main funder, high. Pays for it mainly from the NCEI subactivity of NESDIS's Operations, Research, and Facilities (ORF) appropriation, set each year. NOAA publishes no figure for GHCN-Daily's own share.
- Person 0AC5 (`person-0ac5d373`, person): lead, high
- Person 4151 (`person-41512a63`, person): team member, high
- Person 8411 (`person-8411e03f`, person): team member, high
- Automated quality assurance (Durre et al. 2010) (`ghcnd-automated-qa`, processing step): quality control, high. After a format check, 19 automated tests in five groups, run in this order: basic integrity, outliers, internal and temporal consistency, spatial consistency and "megaconsistency". They flag about 0.3% of values, an…
- Record integrity checks (`ghcnd-record-integrity-checks`, processing step): quality control, high. A second tier, run only occasionally and partly by hand: station climatologies that don't fit the location, large jumps in annual totals (found with the standard normal homogeneity test) and clusters of failed…
- Riverside Technology (`riverside-technology`, organization): contractor, medium. Much of the hands-on team are Riverside Technology contractors at NCEI.
- Person CA73 (`person-ca7389ce`, person): oversees the team, medium
- Neighboring station observations (`neighboring-stations`, reference source): used in quality control, medium. The spatial consistency checks compare a precipitation total with the values at the nearest three to seven neighbors on the day before, the day itself and the day after.
- Station climatologies (`station-climatologies`, reference source): used in quality control, medium. The outlier checks: a total is flagged at nine times the station's 95th percentile for that 29-day window (five times when the day's mean temperature is below freezing).
- WMO extremes archive (`world-precip-extremes`, reference source): used in quality control, medium. The world record exceedance checks use the limits of the WMO World Weather/Climate Extremes Archive (Cerveny et al. 2007).
- Environment and Climate Change Canada station data (`eccc-stations`, dataset): indirect input, low. Most Canadian stations reach Daymet through GHCN-Daily's Environment Canada feed. Missing January observations in that feed led to the R1 revision of 2020 and 2021.
- CISESS (`cisess`, organization): cooperative institute, low. Development tasks, not routine production: a cloud processing prototype (2019–20) and a GHCN-D graph database (2021–23). Based at NC State's NCICS in Asheville; the University of Maryland holds the agreement.
- Climate Data Online (`noaa-cdo`, organization): access service, low. Listed among the access methods on NCEI's product page.
- NOAA CPO (`noaa-cpo`, organization): smaller funding route, low. One of the smaller federal funding routes.

## What depends on it directly

- Automated quality assurance (Durre et al. 2010) (`ghcnd-automated-qa`, processing step): direct input, high
- CHC station archive (`chc-station-archive`, dataset): direct input, high
- CHIRPS v3 Daily (`chirps-v3-daily`, dataset): direct input, high
- Daymet V4 R1 (`daymet-daily`, dataset): direct input, high
- Daymet station screening and quality control (`daymet-station-screening`, processing step): direct input, high
- GHCN-Monthly (GHCNm) (`ghcn-monthly`, dataset): built from it, high
- GSN subset (`ghcnd-gsn-subset`, dataset): built from it, high
- GSOM (`gsom`, dataset): built from it, high
- HadGHCND (`hadghcnd`, dataset): built from it, high
- PRISM (`prism`, dataset): direct input, high
- Station screening and checks (`prism-station-screening`, processing step): direct input, high
- USHCN (`ushcn`, dataset): built from it, high
- nClimGrid-Daily (`nclimgrid-daily`, dataset): direct input, high

## Datasets downstream

16 dataset(s) depend on it directly or through a chain of high dependencies: AORC (`aorc`), CHC station archive (`chc-station-archive`), CHIRPS v3 Daily (`chirps-v3-daily`), Daymet annual summaries (`daymet-annual`), Daymet V4 R1 (`daymet-daily`), Daymet monthly summaries (`daymet-monthly`), GHCN-Monthly (GHCNm) (`ghcn-monthly`), GSN subset (`ghcnd-gsn-subset`), gridMET (`gridmet`), GSOM (`gsom`), HadGHCND (`hadghcnd`), nClimGrid-Daily area averages (`nclimgrid-area-averages`), nClimGrid-Daily (`nclimgrid-daily`), PRISM (`prism`), PRISM daily normals (`prism-norm91d`), USHCN (`ushcn`).
Leaving out paths through a processing step (the page's cascade view): 16.

Strengths are derived from the kind of relationship, not judged by a person. See https://harborlighttech.github.io/agu-precipitation-dataset-resilience/llm/workshop/interpret.md.
