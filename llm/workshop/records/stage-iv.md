# NWS AHPS Stage IV radar–gauge precipitation analysis (ST4)

Dataset in the workshop graph. Id `stage-iv`. Short name: Stage IV.

- Owner: NOAA NWS River Forecast Centers and NCEP

## Scores

No R* or UReDI assessment is recorded for this dataset.

## What it depends on

- NEXRAD radars (`nexrad`, observing system): observing system, high. The WSR-88D radars behind Stage IV.

## What depends on it directly

- Hourly split (`narr-hourly-split`, processing step): direct input, high
- Radar-aided interpolation and besting (`prism-rai-besting`, processing step): direct input, high
- PERSIANN-CDR (`persiann-cdr-daily`, dataset): historical source, low

## Datasets downstream

5 dataset(s) depend on it directly or through a chain of high dependencies: AORC (`aorc`), gridMET (`gridmet`), NARR Daily (`narr-daily`), PRISM (`prism`), PRISM daily normals (`prism-norm91d`).
Leaving out paths through a processing step (the page's cascade view): 0.

Strengths are derived from the kind of relationship, not judged by a person. See https://harborlighttech.github.io/agu-precipitation-dataset-resilience/llm/workshop/interpret.md.
