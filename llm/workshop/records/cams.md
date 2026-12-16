# CAMS (Climate Anomaly Monitoring System) monthly station reports

Dataset in the workshop graph. Id `cams`. Short name: CAMS.

- Owner: NOAA CPC

## Scores

No R* or UReDI assessment is recorded for this dataset.

## What it depends on

- CLIMAT reports (`climat-reports`, observing system): observing system, high. CAMS relies heavily on the WMO's CLIMAT monthly reports.
- SYNOP reports (WMO GTS) (`synop-gts`, observing system): observing system, high. Since 1981 CAMS's reports have come in real time over the GTS.
- NCAR historical records (`ncar-historical-records`, dataset): historical source, low. CAMS's monthly data before 1981: historical station records collected and edited by NCAR.

## What depends on it directly

- EOF reconstruction (PREC/O) (`prec-eof-reconstruction`, processing step): direct input, high
- PREC/L (`precl`, dataset): direct input, high
- Station matching and QC (`precl-station-merge-qc`, processing step): direct input, high
- Xie et al. (1996) (`xie-1996`, dataset): indirect input, low

## Datasets downstream

2 dataset(s) depend on it directly or through a chain of high dependencies: PREC (`prec`), PREC/L (`precl`).
Leaving out paths through a processing step (the page's cascade view): 2.

Strengths are derived from the kind of relationship, not judged by a person. See https://harborlighttech.github.io/agu-precipitation-dataset-resilience/llm/workshop/interpret.md.
