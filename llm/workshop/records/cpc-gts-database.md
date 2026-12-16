# CPC's GTS daily gauge database (since October 1977)

Dataset in the workshop graph. Id `cpc-gts-database`. Short name: CPC GTS gauge database.

- Owner: NOAA CPC

## Scores

No R* or UReDI assessment is recorded for this dataset.

## What it depends on

- SYNOP reports (WMO GTS) (`synop-gts`, observing system): observing system, high. The reports come over the WMO Global Telecommunication System; when France stopped sending its reports in the old text format in January 2025, about 80 of the analysis's 0.5° boxes over France lost all their gauges.

## What depends on it directly

- Automated gauge QC (`cpc-gauge-qc`, processing step): direct input, high

## Datasets downstream

9 dataset(s) depend on it directly or through a chain of high dependencies: CHIRPS v3 Daily (`chirps-v3-daily`), CMORPH-CDR (`cmorph-cdr`), CPC Unified (`cpc-unified`), FROGS (`frogs`), GPCP Daily V3.3 (`gpcp-daily`), GPCP V3.3 Monthly (`gpcp-monthly-v33`), IMERG Late V07 (`imerg-late-run`), IMERG V07 Final (`imerg-v07-final`), MERRA-2 (`merra-2`).
Leaving out paths through a processing step (the page's cascade view): 0.

Strengths are derived from the kind of relationship, not judged by a person. See https://harborlighttech.github.io/agu-precipitation-dataset-resilience/llm/workshop/interpret.md.
