# ERA5 (ECMWF Reanalysis v5)

Dataset in the workshop graph. Id `era5`. Short name: ERA5.

- Owner: ECMWF

## Scores

No R* or UReDI assessment is recorded for this dataset.

## What it depends on

Nothing recorded.

## What depends on it directly

- Daily disaggregation (`chirps-daily-split`, processing step): direct input, high
- ERA5 gap filling (`chirp3-era5-fill`, processing step): direct input, high
- Ratio anomalies (`tc-ratio-anomalies`, processing step): direct input, high

## Datasets downstream

3 dataset(s) depend on it directly or through a chain of high dependencies: CHIRPS v3 Daily (`chirps-v3-daily`), TerraClimate (`terraclimate`), TerraClimate +2/+3 °C scenarios (`terraclimate-scenarios`).
Leaving out paths through a processing step (the page's cascade view): 0.

Strengths are derived from the kind of relationship, not judged by a person. See https://harborlighttech.github.io/agu-precipitation-dataset-resilience/llm/workshop/interpret.md.
