# GHCN version 2 monthly precipitation (NOAA NCDC, now NCEI)

Dataset in the workshop graph. Id `ghcn-v2`. Short name: GHCN v2 (monthly).

- Owner: NOAA NCEI

## Scores

No R* or UReDI assessment is recorded for this dataset.

## What it depends on

Nothing recorded.

## What depends on it directly

- PREC/L (`precl`, dataset): direct input, high
- Station matching and QC (`precl-station-merge-qc`, processing step): direct input, high
- TerraClimate (`terraclimate`, dataset): validated against, medium
- Xie et al. (1996) (`xie-1996`, dataset): indirect input, low

## Datasets downstream

2 dataset(s) depend on it directly or through a chain of high dependencies: PREC (`prec`), PREC/L (`precl`).
Leaving out paths through a processing step (the page's cascade view): 2.

Strengths are derived from the kind of relationship, not judged by a person. See https://harborlighttech.github.io/agu-precipitation-dataset-resilience/llm/workshop/interpret.md.
