# CHC station archive (all CHIRPS station sources)

Dataset in the workshop graph. Id `chc-station-archive`. Short name: CHC station archive.

- Owner: UCSB Climate Hazards Center

## Scores

No R* or UReDI assessment is recorded for this dataset.

## What it depends on

- GHCN-Daily (`ghcn-daily`, dataset): direct input, high. About 6,600 daily stations, used in the Preliminary and Final products.
- GHCN-Monthly (GHCNm) (`ghcn-monthly`, dataset): direct input, high. GHCN-Monthly version 4 precipitation: about 12,000 monthly stations, Final only. Left out of the September and October 2025 Final products after the US government shutdown.
- GTS (CPC CADB) (`cpc-cadb`, dataset): direct input, high. About 6,400 daily GTS stations, cited to NOAA CPC's Climate Anomaly Database (CADB v2), used in the Preliminary and Final products.
- Global Summary of the Day (GSOD) (`gsod`, dataset): direct input, high. About 5,400 daily stations, Preliminary and Final, until NOAA ended GSOD on 29 August 2025.
- MCDW (`mcdw`, dataset): direct input, high. About 2,000 monthly stations, Final only.
- SSOD version 2 (`ssod-v2`, dataset): direct input, high. GSOD's successor, now listed among the Preliminary sources.
- Rain gauges (`rain-gauges`, instrument): instrument, high. The rain gauges of every station source in CHC's archive; the CHIRPS documents don't give their types. CHC corrects their readings for wind-driven undercatch.
- Other national met services (`national-met-services`, organization): contributing network, high. National and regional services share their stations with CHC: in December 2024 among others Brazil's CEMADEN (2,300) and INMET, Germany's DWD (1,872), the Meteorological Service of Canada (842, monthly only),…

## What depends on it directly

- Station QC (`chirps-station-qc`, processing step): direct input, high

## Datasets downstream

1 dataset(s) depend on it directly or through a chain of high dependencies: CHIRPS v3 Daily (`chirps-v3-daily`).
Leaving out paths through a processing step (the page's cascade view): 0.

Strengths are derived from the kind of relationship, not judged by a person. See https://harborlighttech.github.io/agu-precipitation-dataset-resilience/llm/workshop/interpret.md.
