# MERRA-2: Modern-Era Retrospective analysis for Research and Applications, Version 2

Dataset in the workshop graph. Id `merra-2`. Short name: MERRA-2.

A global atmospheric reanalysis that combines observations with a numerical weather model to give a consistent record from 1980. NASA GMAO produces it on NASA's NCCS supercomputers and GES DISC archives and distributes it.

- Kind: Global atmospheric reanalysis
- Owner: NASA GMAO
- Curator: NASA GMAO (producer); NASA GES DISC (archive); NASA Goddard Earth Sciences Data and Information Services Center (GES DISC); NASA; Archive and distribution
- Archive: NASA GES DISC; AWS Open Data
- Provider: NASA Goddard Earth Sciences Data and Information Services Center (GES DISC); produced by NASA GMAO
- Version: 2
- Period of record: January 1980 - Present
- Update status: Ongoing; updated monthly, about three weeks after each month ends (17-28 days from May 2024 to October 2026).
- Precipitation basis: Reanalysis; the precipitation reaching the land surface is corrected with gauge (CPC Unified) and satellite-gauge (CMAP, scaled to GPCP v2.1) analyses
- Coverage: Global
- Spatial resolution: 0.5° × 0.625° (about 50 km); 0.5° latitude × 0.625° longitude (about 50 km)
- Temporal resolution: Hourly and monthly precipitation
- Notes: NASA's global atmospheric reanalysis: a frozen weather model and assimilation system (GEOS-5.12.4) combined with past observations. Its total precipitation (PRECTOT) comes from the model. A corrected field (PRECTOTCORR), which drives the land surface, uses CPC Unified gauge analyses over land outside Africa and CMAP pentads over Africa, scaled to a GPCP v2.1 climatology; the correction is full strength equatorward of 42.5° latitude, tapers off to 62.5°, and is model-only beyond that and over the oceans.

No DOI covers MERRA-2 as a whole: NASA gives each collection its own DOI.

10.5067/7MCPBJ41Y0K6 (NASA GES DISC; M2T1NXFLX, hourly surface flux diagnostics, with total and bias-corrected precipitation)
- DOI: https://doi.org/10.5067/7MCPBJ41Y0K6

## Scores

- R* (0–100, higher = more vulnerable): 50.5, 64. Median 57.3, tier Stabilize and mirror.
- UReDI priority (0–100, higher = higher priority): 38, 38. Median 38.

| Framework | Source | Scorer | Experience | Score | Tier | D | P | RRS | DIRS | Date |
|---|---|---|---|---|---|---|---|---|---|---|
| R* | Web-research suggestion | not a scorer |  | not scored (not counted) |  | 75 |  |  |  | 2026-12-15 |
| UReDI | Web-research suggestion | not a scorer |  | not scored (not counted) |  |  |  |  |  | 2026-12-15 |
| R* | R* Scoring Calculator | Scorer EA1E | light user | 50.5 | Stabilize & Mirror | 20 | 60 | 0 | 45 | 2026-12-15 |
| UReDI | UReDI Calculator | Scorer EA1E | light user | 38 | Moderate Priority |  |  |  |  | 2026-12-15 |
| R* | R* Scoring Calculator | Scorer 5E36 | light user | 64 | Stabilize & Mirror | 50 | 60 | 0 | 60 | 2026-12-15 |
| UReDI | UReDI Calculator | Scorer 5E36 | light user | 38 | Moderate Priority |  |  |  |  | 2026-12-15 |
| R* | R* Vulnerability Scoring page | Scorer A6E0 | heavy user | not scored |  | 75 |  |  |  | 2026-12-15 |

## What it depends on

- CMAP (`cmap`, dataset): built from it, high. MERRA-2's corrected land precipitation uses CMAP's real-time pentads over Africa, rescaled to GPCP V2.1, since September 2009.
- CPC Unified (`cpc-unified`, dataset): direct input, high. CPC's daily 0.5° gauge analysis (CPCU: V1.0 for 1979–2005, real time from 2006) is the correction over land outside Africa, from CPC's server. GMAO has found spurious jumps after the 2006 switch and isolated bad values.
- NASA GES DISC (`nasa-ges-disc`, organization): maintained and distributed by, high. The archive of record: all 104 collections, each with its own DOI, in Earthdata Cloud (AWS us-west-2).
- NASA GMAO (`nasa-gmao`, organization): produces it, high. Runs the system on NCCS's Discover supercomputer at Goddard and publishes each month about three weeks after it ends; it calls itself "not an operational center".
- NASA MAP program (`nasa-map-program`, organization): main funder, high. "Development of the GEOS data assimilation system and the MERRA-2 project were funded by NASA's Modeling Analysis and Prediction program"; no amount is published.
- Person 8DA1 (`person-8da16eee`, person): team member, high
- Person E766 (`person-e7662f79`, person): lead, high
- Catchment land model (`catchment-lsm`, processing step): processing method, high. The Catchment land surface model (Koster et al. 2000) is forced with the corrected precipitation for soil moisture, runoff and the land's exchanges with the atmosphere.
- GPCP V2.2 (`gpcp-v22`, dataset): validated against, medium. GMAO evaluates the corrected and model precipitation by time-series correlation against GPCP V2.2.
- ADNET (`adnet`, organization): contractor, medium. GLOMAS (80GSFC26D0007, from 15 March 2026, ceiling $85 million) supports and maintains GMAO's GEOS model and assimilation system. SSAI protested and NASA said it would pull the award back, but it was still ADNET's on…
- SSAI and NASA GSFC (`ssai-gsfc`, organization): contractor, medium. Its SAMDA contract (NNG17HP01C) carried GMAO's support from March 2017 and ended on 31 May 2025; eleven of the 2017 paper's authors gave SSAI. GEOS support staff moved to ADNET from March 2026.
- Person 1F29 (`person-1f299bae`, person): oversees the team, medium
- GESTAR II (`gestar-ii`, organization): cooperative institute, low. The UMBC-led cooperative agreement for university researchers at Goddard ($72 million over 3 years from 2021, extended through 2026): 29–30 of GMAO's directory entries, Allison Collow among them. No GESTAR III…
- NASA Earth Science (`nasa-earth-science`, organization): smaller funding route, low. Earth Science Data Systems pays for ESDIS and the DAACs, GES DISC among them ($263.2 million FY2025 request); GES DISC's share isn't published.
- NASA Earthdata (`nasa-earthdata`, organization): access service, low. Dataset discovery, the CMR records and the Earthdata Login every download needs. The AWS Registry of Open Data entry (nasa-merra-2) points to GES DISC's own bucket, not a copy.
- OPeNDAP, subsetters, Giovanni (`ges-disc-services`, organization): access service, low. OPeNDAP in the Cloud (MERRA-2's collections moved in May 2025 and April 2026) and Giovanni, whose MERRA-2 variables came back on 20 April 2026; the on-premises HTTPS and OPeNDAP ended by 30 September 2026.

## What depends on it directly

- GPCP Daily V3.3 (`gpcp-daily`, dataset): built from it, high
- GPCP V3.3 Monthly (`gpcp-monthly-v33`, dataset): built from it, high
- IMERG V07 Final (`imerg-v07-final`, dataset): built from it, high

## Datasets downstream

5 dataset(s) depend on it directly or through a chain of high dependencies: CHIRPS v3 Daily (`chirps-v3-daily`), GPCP Daily V3.3 (`gpcp-daily`), GPCP V3.3 Monthly (`gpcp-monthly-v33`), IMERG Late V07 (`imerg-late-run`), IMERG V07 Final (`imerg-v07-final`).
Leaving out paths through a processing step (the page's cascade view): 3.

Strengths are derived from the kind of relationship, not judged by a person. See https://harborlighttech.github.io/agu-precipitation-dataset-resilience/llm/workshop/interpret.md.
