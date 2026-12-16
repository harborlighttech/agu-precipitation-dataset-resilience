# CHPclim v2 (Climate Hazards Center Precipitation Climatology, version 2, 1991–2020)

Dataset in the workshop graph. Id `chpclim-v2`. Short name: CHPclim v2.

- Owner: UCSB Climate Hazards Center

## Scores

No R* or UReDI assessment is recorded for this dataset.

## What it depends on

- CHPclim v1 (`chpclim-v1`, dataset): indirect input, low. The first CHC climatology, which CHIRPS v2 was built on. It is one of CHPclim v2's inputs.
- Digital elevation model (DEM) (`dem`, dataset): indirect input, low. Elevation (not precipitation) is one of CHPclim v2's inputs, to resolve terrain-driven gradients; the elevation model isn't named.
- GPCC normals (`gpcc-normals`, dataset): indirect input, low. GPCC's gauge-undercatch-corrected long-term monthly normals, with CHC's own station normals: more than 84,000 normals in all went into CHPclim v2. CHC's documents give GPCC's share as about 72,000 (the paper) or…
- IMERG V06 Final (`imerg-v06-final`, dataset): indirect input, low. Two roles: mean monthly IMERG V06 Final precipitation is one of CHPclim v2's inputs, and its 2001–2023 monthly values give the station blending its local decorrelation slopes, which set how far each station's…

## What depends on it directly

- CHIRP3 (`chirp3`, processing step): direct input, high

## Datasets downstream

1 dataset(s) depend on it directly or through a chain of high dependencies: CHIRPS v3 Daily (`chirps-v3-daily`).
Leaving out paths through a processing step (the page's cascade view): 0.

Strengths are derived from the kind of relationship, not judged by a person. See https://harborlighttech.github.io/agu-precipitation-dataset-resilience/llm/workshop/interpret.md.
