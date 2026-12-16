# Global Summary of the Day (GSOD)

Dataset in the workshop graph. Id `gsod`. Short name: Global Summary of the Day (GSOD).

- Owner: NOAA NCEI

## Scores

No R* or UReDI assessment is recorded for this dataset.

## What it depends on

- SYNOP reports (WMO GTS) (`synop-gts`, observing system): observing system, high. Stations send coded observations, with 6- or 12-hour precipitation totals and an optional 24-hour climatological summary, over the WMO Global Telecommunication System.
- Integrated Surface Database (ISD) (`isd`, dataset): indirect input, low. NCDC's Integrated Surface Dataset (DSI-3505) archives the SYNOP reports the Global Summary of the Day is built from. It also feeds GHCN-Daily directly: the WBAN/ASOS Summary of the Day comes from it (flag `W`).

## What depends on it directly

- CHC station archive (`chc-station-archive`, dataset): direct input, high
- Location screening (`ghcnd-location-screening`, processing step): secondary input, low

## Datasets downstream

2 dataset(s) depend on it directly or through a chain of high dependencies: CHC station archive (`chc-station-archive`), CHIRPS v3 Daily (`chirps-v3-daily`).
Leaving out paths through a processing step (the page's cascade view): 1.

Strengths are derived from the kind of relationship, not judged by a person. See https://harborlighttech.github.io/agu-precipitation-dataset-resilience/llm/workshop/interpret.md.
