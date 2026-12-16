# CPC's 1/8° daily gauge analysis over the conterminous US (with PRISM), as prepared for NARR

Dataset in the workshop graph. Id `cpc-conus-gauge-narr`. Short name: CPC CONUS gauge analysis (1/8°).

- Owner: NOAA CPC

## Scores

No R* or UReDI assessment is recorded for this dataset.

## What it depends on

- Rain gauges (`rain-gauges`, instrument): instrument, high. The gauges behind CPC's analyses (and, until 2002, its Canadian and hourly ones); their types and counts aren't given for NARR.
- PRISM (`prism`, dataset): indirect input, low. A fixed PRISM precipitation climatology (the "mountain mapper") shapes CPC's CONUS gauge analysis for terrain.

## What depends on it directly

- Hourly split (`narr-hourly-split`, processing step): direct input, high

## Datasets downstream

1 dataset(s) depend on it directly or through a chain of high dependencies: NARR Daily (`narr-daily`).
Leaving out paths through a processing step (the page's cascade view): 0.

Strengths are derived from the kind of relationship, not judged by a person. See https://harborlighttech.github.io/agu-precipitation-dataset-resilience/llm/workshop/interpret.md.
