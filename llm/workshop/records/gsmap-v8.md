# GSMaP V8 Gauge: Global Satellite Mapping of Precipitation, gauge-adjusted (algorithm version 8)

Dataset in the workshop graph. Id `gsmap-v8`. Short name: GSMaP V8; GSMaP_Gauge; GSMaP_MVK+gauge; GSMaP_Hourly.

Hourly precipitation on a 0.1° grid from 60°S to 60°N. Passive microwave radiometers on the GPM Core Observatory and partner satellites give the rain estimates; geostationary infrared images, through cloud motion vectors and a Kalman filter, fill the time between microwave passes (GSMaP_MVK). GSMaP_Gauge adjusts these so that daily totals match NOAA CPC's daily gauge analysis. Algorithm version 8 (product version 05) was released on 1 December 2021 and reprocessed back to January 1998.

- Kind: Gridded satellite precipitation estimates (passive microwave and infrared), adjusted to gauges
- Curator: JAXA Earth Observation Research Center (EORC); JAXA Earth Observation Research Center (EORC); Japan Aerospace Exploration Agency (JAXA); Produces and distributes GSMaP
- Archive: JAXA G-Portal; JAXA EORC GSMaP FTP (suspended since November 2026); Google Earth Engine (copy)
- Provider: Japan Aerospace Exploration Agency (JAXA), Earth Observation Research Center (EORC)
- Version: Algorithm version 8 (v8) = product version 05 (V05)
- Period of record: 1 Jan 1998 - Present
- Update status: Ongoing: new hourly V8 files still arrive (Google Earth Engine's V8 collection ran to 10 December 2026), but V8 is no longer the newest version: JAXA released product version 06 (algorithm version 9) on 19 October 2026. JAXA's EORC websites and GSMaP FTP have been suspended since November 2026 after unauthorized access; G-Portal still serves the data.
- Precipitation basis: Satellite (passive microwave + IR); daily gauge adjustment with NOAA CPC's gauge analysis
- Coverage: Quasi-global
- Spatial resolution: 0.1°; 0.1° × 0.1° (about 11 km at the equator)
- Temporal resolution: Hourly (daily and monthly products also available)
- Notes: Hourly precipitation on a 0.1° grid from JAXA's Global Satellite Mapping of Precipitation. Passive microwave radiometers on the GPM constellation give the rain estimates, and geostationary infrared images move them forward and backward in time between passes (the standard GSMaP_MVK product). GSMaP_Gauge, this card, adjusts GSMaP_MVK so its daily totals match NOAA CPC's daily gauge analysis. Near-real-time versions (GSMaP_NRT and GSMaP_Gauge_NRT, about 4 hours after observation) are replaced by the standard files later.

Algorithm version 8 is JAXA's product version 05 (first released 1 December 2021; reprocessed back to January 1998). JAXA warns that the 1998–2000 data, made with GridSat-B1 infrared, have not been fully evaluated. The DOI is JAXA's for the whole "GSMaP(Hourly)" collection, which also covers product version 06 (algorithm version 9, from 19 October 2026). Downloads from G-Portal need a free registration.
- DOI: https://doi.org/10.57746/EO.01gs73bkt358gfpy92y2qns5e9

## Scores

- R* (0–100, higher = more vulnerable): none. No scored assessment.
- UReDI priority (0–100, higher = higher priority): none. No scored assessment.

| Framework | Source | Scorer | Experience | Score | Tier | D | P | RRS | DIRS | Date |
|---|---|---|---|---|---|---|---|---|---|---|
| UReDI | Web-research suggestion | not a scorer |  | not scored (not counted) |  |  |  |  |  | 2026-12-15 |
| R* | R* Vulnerability Scoring page | Scorer A6E0 | never used | not scored |  |  |  |  |  | 2026-12-15 |

## What it depends on

- Person C3C6 (`person-c3c6972c`, person): lead, high

## What depends on it directly

Nothing recorded.

## Datasets downstream

No dataset is recorded as depending on it.


Strengths are derived from the kind of relationship, not judged by a person. See https://harborlighttech.github.io/agu-precipitation-dataset-resilience/llm/workshop/interpret.md.
