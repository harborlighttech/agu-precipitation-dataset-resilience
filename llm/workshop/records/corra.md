# GPM Combined Radar–Radiometer Algorithm product (CORRA; CORRA-T in the TRMM era)

Dataset in the workshop graph. Id `corra`. Short name: CORRA.

- Owner: NASA GPM team

## Scores

No R* or UReDI assessment is recorded for this dataset.

## What it depends on

- GPM 2A-DPR (`gpm-2adpr`, dataset): built from it, high. The DPR–GMI combined algorithm (2B-CORRA) takes the DPR's reflectivity profiles with the preparation, vertical profile, SRT and classification results.
- GPM Core Observatory (`gpm-core-observatory`, observing system): observing system, high. GMI is the reference every microwave sensor is intercalibrated to; GMI with JAXA's Dual-frequency Precipitation Radar makes CORRA, the calibration standard. The DPR doesn't enter IMERG directly.
- TRMM (TMI and PR) (`trmm`, observing system): observing system, high. In the TRMM era (1998 to 2014) the TRMM radar–radiometer product CORRA-T is the calibration standard, extended beyond 35° with the GPM-era curves.

## What depends on it directly

- Microwave calibration to CORRA (`imerg-pmw-intercalibration`, processing step): direct input, high

## Datasets downstream

3 dataset(s) depend on it directly or through a chain of high dependencies: CHIRPS v3 Daily (`chirps-v3-daily`), GPCP Daily V3.3 (`gpcp-daily`), IMERG Late V07 (`imerg-late-run`).
Leaving out paths through a processing step (the page's cascade view): 0.

Strengths are derived from the kind of relationship, not judged by a person. See https://harborlighttech.github.io/agu-precipitation-dataset-resilience/llm/workshop/interpret.md.
