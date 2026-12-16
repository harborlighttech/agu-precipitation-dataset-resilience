# CMORPH-CDR v1: CPC Morphing Technique Climate Data Record

Dataset in the workshop graph. Id `cmorph-cdr`. Short name: CMORPH-CDR; CMORPH; CMORPH CDR.

A NOAA climate data record of precipitation estimated from satellite passive microwave observations, with geostationary infrared used to move the estimates between passes, then bias-corrected against CPC's daily gauge analysis over land and GPCP pentads over ocean. It was reprocessed with a fixed algorithm (CPC's operational code of 2009) to give a consistent record from 1998.

- Kind: Gridded satellite-derived precipitation estimates
- Owner: NOAA CPC; NOAA NCEI archives it
- Curator: Pingping Xie (NOAA CPC, principal investigator); NOAA NCEI archives the CDR; NOAA National Centers for Environmental Information (NCEI); NOAA NCEI; Archive and CDR stewardship
- Archive: NOAA NCEI; NOAA CPC; NSF NCAR GDEX; AWS, Google Cloud and Microsoft Azure copies
- Provider: NOAA National Centers for Environmental Information (NCEI); produced by NOAA's Climate Prediction Center (CPC)
- Version: 1
- Period of record: 1 Jan 1998 - Present
- Update status: Ongoing; produced monthly by hand at CPC, about 4-5 months behind real time (June 2026 was posted in November 2026).
- Precipitation basis: Satellite passive microwave, moved between passes with geostationary IR
- Coverage: Quasi-global
- Spatial resolution: About 8 km (30-minute); 0.25° (hourly and daily); About 8 km at the equator (30-minute); 0.25° × 0.25° (hourly and daily)
- Temporal resolution: 30-minute (hourly and daily also available)
- Notes: Precipitation estimated from passive microwave instruments on polar-orbiting satellites; geostationary infrared imagery tracks how rain systems move between microwave passes, and the estimates are "morphed" along those paths. Over land the estimates are bias-corrected against CPC's daily gauge analysis, and over ocean against GPCP pentads. This is NOAA's reprocessed, bias-corrected Climate Data Record, Version 1, starting in 1998. CPC's original operational CMORPH, from December 2002, is a separate product, and CPC is now developing its successor, CMORPH2.
- DOI: https://doi.org/10.25921/w9va-q159

## Scores

- R* (0–100, higher = more vulnerable): 28, 38.5. Median 33.3, tier Monitor.
- UReDI priority (0–100, higher = higher priority): 19. Median 19.

| Framework | Source | Scorer | Experience | Score | Tier | D | P | RRS | DIRS | Date |
|---|---|---|---|---|---|---|---|---|---|---|
| R* | Web-research suggestion | not a scorer |  | not scored (not counted) |  |  |  |  |  | 2026-12-15 |
| UReDI | Web-research suggestion | not a scorer |  | not scored (not counted) |  |  |  |  |  | 2026-12-15 |
| UReDI | UReDI Calculator | Scorer BF98 | heavy user | not scored |  |  |  |  |  | 2026-12-14 |
| R* | R* Scoring Calculator | Scorer CBC4 | expert | 28 | Monitor | 0 | 25 | 20 | 45 | 2026-12-15 |
| R* | R* Vulnerability Scoring page | Scorer A5AF | expert | 38.5 | Monitor | 0 | 60 | 20 | 45 | 2026-12-15 |
| UReDI | UReDI Calculator | Scorer A5AF | expert | 19 | Low Priority |  |  |  |  | 2026-12-15 |
| R* | R* Vulnerability Scoring page | Scorer A6E0 | never used | not scored |  |  |  |  |  | 2026-12-15 |

## What it depends on

- NOAA CPC (`noaa-cpc`, archive): produces it, high. Makes it on a CPC workstation, from the inputs to the bias correction, and hands NCEI a package each month; Pingping Xie is the principal investigator.
- NOAA NCEI (`noaa-ncei`, archive): maintained and distributed by, high. The archive of record and distributor (record C00948, DOI 10.25921/w9va-q159), with the C-ATBD, technical note and source code; NCAR GDEX and three NOAA Open Data Dissemination buckets copy its files.
- CPC Unified (`cpc-unified`, dataset): built from it, high. Over land, CMORPH's bias-corrected record is corrected against CPC's daily gauge analysis.
- NOAA CDR Program (`noaa-cdr-program`, organization): main funder, high. Paid for building the CDR (CPC, 2015); the program ended in NCEI's 2015 reorganization, and no later funding route of the dataset's own was found: it is made from CPC's line.
- NOAA NWS (`noaa-nws`, organization): main funder, high. NWS's "Analyze, Forecast and Support" line, which funds CPC, pays for the federal staff who make it (Xie and Wu); no line, award or contract names CMORPH, and its share isn't published. CPC has been merged into the…
- Person 2FE2 (`person-2fe2135c`, person): team member, high
- Person 6904 (`person-69041129`, person): team member, high
- 30-minute, hourly and daily products (`cmorph-cdr-products`, processing step): processing method, high. The bias-corrected fields are written at 30 minutes and 8 km, and as hourly and daily 0.25° grids.
- CISESS (`cisess`, organization): cooperative institute, low. Scientists from CISESS and NCEI "contributed to the development" of the CDR; CISESS NC supplied NCEI's product lead for it (Olivier Prat, 2020–23) under the CISESS cooperative agreement.
- NOAA NESDIS (`noaa-nesdis`, organization): smaller funding route, low. Pays for NCEI's archive and stewardship through NCEI's line of NESDIS's budget; there is no CDR line, and CMORPH's share isn't published.

## What depends on it directly

Nothing recorded.

## Datasets downstream

No dataset is recorded as depending on it.


Strengths are derived from the kind of relationship, not judged by a person. See https://harborlighttech.github.io/agu-precipitation-dataset-resilience/llm/workshop/interpret.md.
