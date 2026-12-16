# TMPA 3B42 V7: TRMM Multi-satellite Precipitation Analysis

Dataset in the workshop graph. Id `tmpa`. Short name: TMPA; TMPA 3B42; TRMM 3B42; TRMM_3B42.

Precipitation estimates every 3 hours on a 0.25° grid between 50°S and 50°N, from January 1998 to December 2019. Passive microwave estimates from TRMM and other satellites are calibrated to TRMM's combined radar and microwave imager product and merged; geostationary infrared estimates, calibrated to the microwave, fill the gaps. In each grid box the 3-hourly values are then scaled to sum to the monthly satellite-gauge analysis (3B43), which uses GPCC gauge analyses. From October 2014 the calibration was climatological, because TRMM's radar data ended. The technical documentation calls the data set the "TRMM and Other Data Precipitation Data Set".

- Kind: Gridded satellite-derived precipitation estimates (multi-satellite, with a monthly gauge adjustment)
- Owner: NASA
- Curator: George J. Huffman (NASA GSFC); George J. Huffman; NASA Goddard Space Flight Center; Project leader
- Archive: NASA GES DISC; NASA PPS
- Provider: NASA Goddard Space Flight Center: the TMPA team in the Mesoscale Atmospheric Processes Laboratory (G.J. Huffman, D.T. Bolvin, E.J. Nelkin, R.F. Adler) and the Precipitation Processing System (PPS; E.F. Stocker) made it; NASA GES DISC archives it
- Version: V7 (files for January 2000 to September 2010 are labelled 7A, after a reprocessing)
- Period of record: January 1998 - December 2019
- Update status: Ended: the last data are for 31 December 2019. NASA replaced it with IMERG, and no further version will be made.
- Precipitation basis: Satellite (passive microwave + IR, calibrated to the TRMM radar and microwave imager); monthly gauge adjustment
- Coverage: Quasi-global
- Spatial resolution: 0.25°; 0.25° × 0.25°
- Temporal resolution: 3-hourly (monthly 3B43 and a daily sum also available)
- Notes: NASA's multi-satellite precipitation analysis from the TRMM era. Passive microwave estimates from many satellites, calibrated to TRMM's radar and microwave imager, are combined every 3 hours on a 0.25° grid between 50°S and 50°N, with gaps filled by geostationary infrared estimates. Each month the 3-hourly values are scaled to sum to the monthly satellite-gauge analysis (3B43), which uses GPCC gauge analyses.

Production ended with the data for December 2019; NASA points users to IMERG, which was reprocessed back over the TRMM era. From October 2014, after TRMM's radar stopped, 3B42 used a climatological calibration, so its makers recommend January 1998 to September 2014 for the most homogeneous record. The near-real-time 3B42RT is a separate product with its own DOI.
- DOI: https://doi.org/10.5067/TRMM/TMPA/3H/7

## Scores

- R* (0–100, higher = more vulnerable): 27.5. Median 27.5, tier Monitor.
- UReDI priority (0–100, higher = higher priority): none. No scored assessment.

| Framework | Source | Scorer | Experience | Score | Tier | D | P | RRS | DIRS | Date |
|---|---|---|---|---|---|---|---|---|---|---|
| UReDI | Web-research suggestion | not a scorer |  | not scored (not counted) |  |  |  |  |  | 2026-12-15 |
| R* | R* Vulnerability Scoring page | Scorer A6E0 | expert, heavy user | 27.5 | Monitor | 0 | 25 | 0 | 0 | 2026-12-15 |

## What it depends on

- Person 88A8 (`person-88a8c176`, person): lead, high

## What depends on it directly

Nothing recorded.

## Datasets downstream

No dataset is recorded as depending on it.


Strengths are derived from the kind of relationship, not judged by a person. See https://harborlighttech.github.io/agu-precipitation-dataset-resilience/llm/workshop/interpret.md.
