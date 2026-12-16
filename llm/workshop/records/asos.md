# ASOS: Automated Surface Observing System

Dataset in the workshop graph. Id `asos`. Short name: ASOS.

A U.S. network of automated surface weather stations, mostly at airports, run jointly by the National Weather Service (NWS), the Federal Aviation Administration (FAA) and the Department of Defense (DoD). It observes precipitation, temperature, wind, pressure, visibility and clouds around the clock. ASOS is a network rather than one fixed-format dataset: its 1-minute, 5-minute, hourly and climatological products have different identifiers and periods of record. NOAA NCEI is the archive of record for all of them.

- Kind: Station observations (point data, not gridded)
- Owner: NOAA NWS, FAA and DoD
- Curator: NWS ASOS program office (Kenneth Boutin, National Program Manager in 2024); NOAA NCEI archives the data; NOAA National Centers for Environmental Information (NCEI); NOAA NCEI; Data archive, processing and distribution (contact: Customer Engagement Branch)
- Archive: NOAA NCEI
- Provider: NOAA National Centers for Environmental Information (NCEI)
- Period of record: June 1998 - Present (1-minute data; hourly reports go back further at some stations)
- Update status: Ongoing; NCEI's 1-minute files and GHCNh are updated daily.
- Precipitation basis: Gauge-based (heated tipping-bucket and AWPAG weighing gauges)
- Coverage: CONUS
- Spatial resolution: Station points (no fixed grid); Station points; spacing varies geographically
- Temporal resolution: 1-minute, hourly (METAR/SPECI), daily and monthly products
- Notes: Network of about 950 automated weather stations, mostly at airports, run jointly by NWS, FAA and DoD, and scored here as one dataset across its products. Precipitation comes from a heated tipping-bucket gauge or the newer AWPAG weighing gauge, with freezing-rain and present-weather sensors. Amounts are in the 1-minute page 2 files (DSI 6406) and the hourly METAR/SPECI reports, now archived in GHCNh (ISD, which held them before, stopped updating in August 2025). NCEI is the archive of record; the Iowa Environmental Mesonet keeps an independent archive.

No DOI covers the ASOS network as a whole.

10.26023/N3M4-1A0T-ZE0N (NCAR/EOL; 1-minute pages 1 and 2, with precipitation amounts; June 1 to July 31, 2015, about 860 stations)
10.5067/IMPACTS/ASOS/DATA101 (NASA GHRC DAAC; 176 stations in the northeastern U.S. for NASA's IMPACTS winter-storm campaign; December 29, 2019 to March 1, 2023, daily NetCDF-4 files)
- DOI: https://doi.org/10.26023/N3M4-1A0T-ZE0N

## Scores

- R* (0–100, higher = more vulnerable): 48.5. Median 48.5, tier Stabilize and mirror.
- UReDI priority (0–100, higher = higher priority): 38. Median 38.

| Framework | Source | Scorer | Experience | Score | Tier | D | P | RRS | DIRS | Date |
|---|---|---|---|---|---|---|---|---|---|---|
| R* | Web-research suggestion | not a scorer |  | not scored (not counted) |  |  |  |  |  | 2026-12-15 |
| UReDI | Web-research suggestion | not a scorer |  | not scored (not counted) |  |  |  |  |  | 2026-12-15 |
| R* | R* Vulnerability Scoring page | Scorer A6E0 | never used | not scored |  |  |  |  | 75 | 2026-12-15 |
| R* | R* Scoring Calculator | Scorer 4B10 | heavy user | 48.5 | Stabilize & Mirror | 30 | 35 | 0 | 60 | 2026-12-15 |
| UReDI | UReDI Calculator | Scorer 4B10 | heavy user | 38 | Moderate Priority |  |  |  |  | 2026-12-15 |

## What it depends on

- NOAA NCEI (`noaa-ncei`, archive): maintained and distributed by, high. The official climatological archive of all weather observations; it collects, processes and archives the ASOS products.
- Tipping-bucket rain gauges (`tipping-bucket-gauge`, instrument): instrument, high. ASOS's original precipitation gauge; the AWPAG, a weighing gauge, has replaced it at NWS-sponsored sites.
- Weighing precipitation gauges (`weighing-gauge`, instrument): instrument, high. ASOS's All-Weather Precipitation Accumulation Gauge (AWPAG, made by Ott), at NWS-sponsored sites; the Geonor gauges of the U.S. Climate Reference Network; and at some Cooperative Observer stations the Fischer-Porter…
- DoD (`dod`, organization): produces it, high. The third program agency; the Navy and Air Force maintain their own units.
- FAA (`faa`, organization): produces it, high. One of the three program agencies; it owns most of the sites and says the NWS maintains ASOS through an interagency agreement.
- NOAA NWS (`noaa-nws`, organization): produces it, high. One of the three program agencies; its technicians maintain both NWS- and FAA-owned units, and it runs the ASOS Operations and Monitoring Center.
- Person 0AC5 (`person-0ac5d373`, person): lead, high
- Person 70A2 (`person-70a20c2d`, person): lead, high
- Person C847 (`person-c847369e`, person): team member, high
- NWS monitoring and review (`asos-nws-monitoring`, processing step): quality control, high. NWS forecast offices review their area's reports within an hour or two and can disable a sensor giving bad data; the ASOS Operations and Monitoring Center watches the whole network around the clock for late reports,…
- Campbell Scientific (`campbell-scientific`, organization): contractor, medium. Selected in 2019 for the tri-agency Service Life Extension Program ("ASOS 2.0"): it made the new processor hardware, the Acquisition Control Units and data collection packages that apply the algorithms, and delivered…
- CyberData Technologies (`cyberdata-technologies`, organization): contractor, medium. Its staff wrote most of the 2017 AMS paper on modernizing ASOS's hardware and software, with NWS Office of Observations staff. No current owner of the station software or the precipitation algorithm was found.
- NOAA NESDIS (`noaa-nesdis`, organization): smaller funding route, low. Pays for the archive through NCEI's line of NESDIS's budget ($70.0 million enacted for FY2024); ASOS's share isn't published. The network itself is paid for by the three program agencies under a reimbursable…
- NWS API (`nws-api`, organization): access service, low. The NWS's real-time observations API; it keeps 7 days, not an archive.
- aviationweather.gov (`awc-data-api`, organization): access service, low. The Aviation Weather Center's METARs and data API; it keeps 30 days, not an archive.

## What depends on it directly

- ASOS 1-minute data (`asos-1min`, dataset): built from it, high
- ASOS 5-minute data (`asos-5min`, dataset): built from it, high
- GHCN-Daily (`ghcn-daily`, dataset): built from it, high
- GHCNh (`ghcnh`, dataset): built from it, high
- Integrated Surface Database (ISD) (`isd`, dataset): built from it, high
- LCD (`lcd`, dataset): built from it, high
- Location screening (`ghcnd-location-screening`, processing step): direct input, high
- PRISM (`prism`, dataset): contributing network, high
- Station screening and checks (`prism-station-screening`, processing step): contributing network, high
- nClimGrid-Daily (`nclimgrid-daily`, dataset): contributing network, high

## Datasets downstream

22 dataset(s) depend on it directly or through a chain of high dependencies: AORC (`aorc`), ASOS 1-minute data (`asos-1min`), ASOS 5-minute data (`asos-5min`), CHC station archive (`chc-station-archive`), CHIRPS v3 Daily (`chirps-v3-daily`), Daymet annual summaries (`daymet-annual`), Daymet V4 R1 (`daymet-daily`), Daymet monthly summaries (`daymet-monthly`), GHCN-Daily (`ghcn-daily`), GHCN-Monthly (GHCNm) (`ghcn-monthly`), GSN subset (`ghcnd-gsn-subset`), GHCNh (`ghcnh`), gridMET (`gridmet`), GSOM (`gsom`), HadGHCND (`hadghcnd`), Integrated Surface Database (ISD) (`isd`), LCD (`lcd`), nClimGrid-Daily area averages (`nclimgrid-area-averages`), nClimGrid-Daily (`nclimgrid-daily`), PRISM (`prism`), PRISM daily normals (`prism-norm91d`), USHCN (`ushcn`).
Leaving out paths through a processing step (the page's cascade view): 22.

Strengths are derived from the kind of relationship, not judged by a person. See https://harborlighttech.github.io/agu-precipitation-dataset-resilience/llm/workshop/interpret.md.
