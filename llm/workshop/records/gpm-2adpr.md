# GPM 2A-DPR V08: GPM Dual-frequency Precipitation Radar Level 2A Precipitation Profiles

Dataset in the workshop graph. Id `gpm-2adpr`. Short name: GPM 2A-DPR; GPM_2ADPR; 2A-DPR; GPM DPR L2A.

Precipitation profiles retrieved from the Ku-band and Ka-band radars of the Dual-frequency Precipitation Radar on the NASA-JAXA GPM Core Observatory. The joint NASA-JAXA Level 2 algorithm runs on JAXA's calibrated Level 1B data after the Ku-only and Ka-only retrievals (2A-Ku, 2A-Ka); it uses no gauges and no other satellites. It is orbital swath data from 8 March 2014, not a regularly gridded product.

- Kind: Satellite radar precipitation profiles (Level 2 orbital swaths)
- Owner: NASA and JAXA
- Curator: NASA GES DISC (publisher and archive); made by NASA's Precipitation Processing System (PPS) from JAXA's Level 1 data, and processed separately by JAXA for its own copy; NASA Goddard Earth Sciences Data and Information Services Center (GES DISC); NASA Goddard Space Flight Center; Publisher and archive; NASA's metadata names the Earthdata Forum as the maintainer
- Archive: NASA GES DISC; JAXA G-Portal
- Provider: NASA Goddard Space Flight Center: the Precipitation Processing System (PPS) makes it, and the Goddard Earth Sciences Data and Information Services Center (GES DISC) publishes and archives it
- Version: V08
- Period of record: 8 Mar 2014 - Present
- Update status: Ongoing: new V08 orbit files every day (orbit 072449, 6 December 2026, posted at GES DISC on 7 December); the GPM Core Observatory is in its extended mission.
- Precipitation basis: Satellite radar: Ku- and Ka-band Dual-frequency Precipitation Radar (DPR) on the GPM Core Observatory
- Coverage: Quasi-global
- Spatial resolution: About 5 km horizontal; 125 m vertical sampling; About 5 km horizontal
- Temporal resolution: Orbital granules of about 1.5 hours (one orbit each, about 15.5 files a day; swath data, not a regular grid)
- Notes: Vertical profiles of precipitation measured by the Dual-frequency Precipitation Radar on the NASA-JAXA GPM Core Observatory: a Ku-band radar (13.6 GHz; 245 km swath, 278 km since the orbit was raised in November 2023) and a Ka-band radar (35.5 GHz, about 125 km swath). Since V08 each file holds two swaths: FS (dual-frequency where both radars see, Ku-only in the outer swath before May 2018) and HS (Ka high-sensitivity). The full Ku-only and Ka-only retrievals are the separate 2A-Ku and 2A-Ka products. Each file covers one orbit, about 1.5 hours, so a place is seen only when the satellite passes over it; this is not a gridded daily or monthly product. NASA's copy is in netCDF-4 and needs a free NASA Earthdata login; JAXA's own processing is on G-Portal.
- DOI: https://doi.org/10.5067/GPM/DPR/GPM/2A/08

## Scores

- R* (0–100, higher = more vulnerable): 20. Median 20, tier Monitor.
- UReDI priority (0–100, higher = higher priority): none. No scored assessment.

| Framework | Source | Scorer | Experience | Score | Tier | D | P | RRS | DIRS | Date |
|---|---|---|---|---|---|---|---|---|---|---|
| R* | Web-research suggestion | not a scorer |  | not scored (not counted) |  |  |  |  |  | 2026-12-15 |
| UReDI | Web-research suggestion | not a scorer |  | not scored (not counted) |  |  |  |  |  | 2026-12-15 |
| R* | R* Vulnerability Scoring page | Scorer A6E0 | expert, light user | 20 | Monitor | 0 | 0 | 0 | 0 | 2026-12-15 |

## What it depends on

- JAXA G-Portal (`jaxa-gportal`, archive): maintained and distributed by, high. Serves JAXA's own processing of the same algorithm, under JAXA's DOI, V07 and V08.
- JAXA (`jaxa`, organization): produces it, high. Runs the Level 1 algorithm and calibration, leads the DPR algorithm team, and runs its own Level 2 processing at Tsukuba for G-Portal.
- NASA Earth Science (`nasa-earth-science`, organization): main funder, high. GPM's extended mission (extended through FY2026 above its Senior Review target) and the PMM science team; no DPR-only figure.
- NASA GES DISC (`nasa-ges-disc`, organization): maintained and distributed by, high. Archives and publishes NASA's copy (DOI 10.5067/GPM/DPR/GPM/2A/08) in Earthdata Cloud, the full V08 record from 8 March 2014.
- NASA PPS (`nasa-pps`, organization): maintained and distributed by, high. PPS's own archive (arthurhou, STORM) and its near-real-time server (two weeks), with registration.
- Person 36F2 (`person-36f236b2`, person): team member, high
- Person 4113 (`person-411344d1`, person): team member, high
- Person 75A4 (`person-75a475ec`, person): team member, high
- Person A1B2 (`person-a1b2e441`, person): team member, high
- Person DA06 (`person-da0636be`, person): team member, high
- Person DACA (`person-dacabb41`, person): team member, high
- Person EB2A (`person-eb2ab1e6`, person): team member, high
- Person EE09 (`person-ee0949fe`, person): team member, high
- Solver (SLV) (`dpr-slv`, processing step): processing method, high. Solver (SLV): retrieves the drop-size parameters and the precipitation rate profile, from both frequencies where both radars see the pixel and from one elsewhere, using the dual-frequency results nearby. Each module…
- GPM Validation Network (`gpm-gv-network`, observing network): validated against, medium. NASA's Validation Network matches the DPR with WSR-88D and partner ground radars; a NOAA–NASA study of 136 WSR-88D sites (2014–2020) found the DPR 1.0 dB higher in V07. It checks the product; it doesn't feed its…
- RESTEC (`restec`, organization): contractor, medium. JAXA's DPR computing is done by JAXA staff and RESTEC contractors: Takeshi Masaki (now listed with RESTEC), and Naofumi Yoshida and Tomohiko Higashiuwatoko (RESTEC in 2016).
- NASA Earthdata (`nasa-earthdata`, organization): access service, low. Earthdata Search and the CMR record (C4054954501-GES_DISC), which point to GES DISC's files; the HTTPS, OPeNDAP and in-region S3 routes need an Earthdata login. The AWS Registry of Open Data entry (nasa-gpm2adpr)…

## What depends on it directly

- CORRA (`corra`, dataset): built from it, high
- GPM Level 3 radar products (`gpm-dpr-level3`, dataset): built from it, high

## Datasets downstream

5 dataset(s) depend on it directly or through a chain of high dependencies: CHIRPS v3 Daily (`chirps-v3-daily`), CORRA (`corra`), GPCP Daily V3.3 (`gpcp-daily`), GPM Level 3 radar products (`gpm-dpr-level3`), IMERG Late V07 (`imerg-late-run`).
Leaving out paths through a processing step (the page's cascade view): 2.

Strengths are derived from the kind of relationship, not judged by a person. See https://harborlighttech.github.io/agu-precipitation-dataset-resilience/llm/workshop/interpret.md.
