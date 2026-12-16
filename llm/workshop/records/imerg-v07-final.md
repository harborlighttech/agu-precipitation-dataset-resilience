# IMERG V07 Final Run (NASA GPM)

Dataset in the workshop graph. Id `imerg-v07-final`. Short name: IMERG V07 Final.

- Owner: NASA

## Scores

No R* or UReDI assessment is recorded for this dataset.

## What it depends on

- MERRA-2 (`merra-2`, dataset): built from it, high. IMERG's Final Run takes its motion vectors from MERRA-2's hourly precipitation, liquid water and water vapour (the Early and Late Runs use GEOS FP).
- GPM microwave constellation (`passive-microwave-constellation`, observing system): observing system, high. The time-varying constellation of passive-microwave imagers and sounders (TRMM TMI, GPM GMI, the DMSP SSM/I and SSMIS, AMSR-E, AMSR2, AMSU-B, MHS, ATMS), intercalibrated to GPM's GMI and turned into precipitation by…
- CPC merged IR (`cpc-merged-ir`, dataset): indirect input, low. NOAA CPC's merged 4-km geostationary infrared, IMERG's infrared after 6 February 2000.
- GPCC (`gpcc`, dataset): indirect input, low. GPCC's V2022 Full Data (1998–2020) and Monitoring (from 2020) analyses adjust the Final Run's monthly totals, and are the gauge part of GPCP's monthly analysis; they reach the Late Run only through those.
- GridSat-B1 (`gridsat-b1`, dataset): indirect input, low. NOAA NCEI's intercalibrated geostationary infrared archive: the infrared behind PERSIANN-CDR, and IMERG's infrared from 1998 to 6 February 2000. When HIRS, its calibration source, ended in 2024, V3.3 production…

## What depends on it directly

- Calibration to the Final (`imerg-climatological-calibration`, processing step): direct input, high
- Daily IMERG at 0.5° (`gpcp-daily-imerg-avg`, processing step): direct input, high
- Liquid-phase probability (`gpcp-daily-plp`, processing step): direct input, high
- TOVS/AIRS calibrated to IMERG (`gpcp-daily-sounder-calibration`, processing step): direct input, high

## Datasets downstream

3 dataset(s) depend on it directly or through a chain of high dependencies: CHIRPS v3 Daily (`chirps-v3-daily`), GPCP Daily V3.3 (`gpcp-daily`), IMERG Late V07 (`imerg-late-run`).
Leaving out paths through a processing step (the page's cascade view): 0.

Strengths are derived from the kind of relationship, not judged by a person. See https://harborlighttech.github.io/agu-precipitation-dataset-resilience/llm/workshop/interpret.md.
