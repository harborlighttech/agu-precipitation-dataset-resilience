# OPI (OLR Precipitation Index) satellite estimates

Dataset in the workshop graph. Id `opi`. Short name: OPI.

- Owner: NOAA CPC

## Scores

No R* or UReDI assessment is recorded for this dataset.

## What it depends on

- AVHRR OLR (`avhrr-olr`, observing system): observing system, high. Outgoing longwave radiation from the NOAA polar orbiters, behind the OPI, which fills the years before the geostationary and microwave estimates.

## What depends on it directly

- EOF modes from OPI (`prec-eof-modes`, processing step): direct input, high
- Maximum likelihood merging (`cmap-max-likelihood`, processing step): direct input, high

## Datasets downstream

10 dataset(s) depend on it directly or through a chain of high dependencies: CHIRPS v3 Daily (`chirps-v3-daily`), CMAP (`cmap`), GPCP Daily V3.3 (`gpcp-daily`), GPCP V3.3 Monthly (`gpcp-monthly-v33`), GPCP V2.1 pentads (`gpcp-v21-pentad`), IMERG Late V07 (`imerg-late-run`), IMERG V07 Final (`imerg-v07-final`), MERRA-2 (`merra-2`), NARR Daily (`narr-daily`), PREC (`prec`).
Leaving out paths through a processing step (the page's cascade view): 0.

Strengths are derived from the kind of relationship, not judged by a person. See https://harborlighttech.github.io/agu-precipitation-dataset-resilience/llm/workshop/interpret.md.
