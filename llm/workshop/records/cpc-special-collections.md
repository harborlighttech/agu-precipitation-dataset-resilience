# CPC's own daily gauge collections (United States, Mexico, South America, Australia)

Dataset in the workshop graph. Id `cpc-special-collections`. Short name: CPC gauge collections.

- Owner: NOAA CPC

## Scores

No R* or UReDI assessment is recorded for this dataset.

## What it depends on

- COOP (`coop`, observing network): contributing network, high. Named, with the GTS and "other national and international agencies", as a source of the gauge reports.
- Mexico's SMN stations (`mexico-smn-stations`, observing network): contributing network, high. Mexico's weather service supplied the test data of the 2008 paper; CPC's files hold about 1,000 gauge entries over Mexico and Central America in 2025–26, up from about 550 in 2023.

## What depends on it directly

- Automated gauge QC (`cpc-gauge-qc`, processing step): direct input, high

## Datasets downstream

9 dataset(s) depend on it directly or through a chain of high dependencies: CHIRPS v3 Daily (`chirps-v3-daily`), CMORPH-CDR (`cmorph-cdr`), CPC Unified (`cpc-unified`), FROGS (`frogs`), GPCP Daily V3.3 (`gpcp-daily`), GPCP V3.3 Monthly (`gpcp-monthly-v33`), IMERG Late V07 (`imerg-late-run`), IMERG V07 Final (`imerg-v07-final`), MERRA-2 (`merra-2`).
Leaving out paths through a processing step (the page's cascade view): 0.

Strengths are derived from the kind of relationship, not judged by a person. See https://harborlighttech.github.io/agu-precipitation-dataset-resilience/llm/workshop/interpret.md.
