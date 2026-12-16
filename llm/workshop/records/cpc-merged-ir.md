# NOAA CPC merged geostationary infrared (half-hourly, 4 km, 2000–)

Dataset in the workshop graph. Id `cpc-merged-ir`. Short name: CPC merged IR.

- Owner: NOAA CPC

## Scores

No R* or UReDI assessment is recorded for this dataset.

## What it depends on

- Geostationary IR satellites (`geostationary-ir-satellites`, observing system): observing system, high. The thermal infrared imagers of the geostationary weather satellites (GOES, Meteosat, Himawari and others), whose cloud-top brightness temperatures make both infrared archives.

## What depends on it directly

- Cloud motion vectors (`cmorph-motion-vectors`, processing step): direct input, high
- Cold cloud duration (`chirps-ccd`, processing step): direct input, high
- PDIR-Now IR estimates (`imerg-pdir`, processing step): direct input, high
- Snow and ice screening (`cmorph-snow-qc`, processing step): direct input, high
- IMERG Late V07 (`imerg-late-run`, dataset): indirect input, low
- IMERG V07 Final (`imerg-v07-final`, dataset): indirect input, low

## Datasets downstream

4 dataset(s) depend on it directly or through a chain of high dependencies: CHIRPS v3 Daily (`chirps-v3-daily`), CMORPH-CDR (`cmorph-cdr`), GPCP Daily V3.3 (`gpcp-daily`), IMERG Late V07 (`imerg-late-run`).
Leaving out paths through a processing step (the page's cascade view): 0.

Strengths are derived from the kind of relationship, not judged by a person. See https://harborlighttech.github.io/agu-precipitation-dataset-resilience/llm/workshop/interpret.md.
