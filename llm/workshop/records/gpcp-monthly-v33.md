# GPCP V3.3 Monthly satellite–gauge analysis

Dataset in the workshop graph. Id `gpcp-monthly-v33`. Short name: GPCP V3.3 Monthly.

- Owner: NASA GSFC and the GPCP team

## Scores

No R* or UReDI assessment is recorded for this dataset.

## What it depends on

- AIRS V6 precipitation (`airs-precip`, dataset): direct input, high. Precipitation from the Atmospheric Infrared Sounder on NASA's Aqua, by the same method as TOVS, used poleward of 55° from September 2002. V3.3 uses AIRS V6 values reprocessed from infrared only for the whole record,…
- MERRA-2 (`merra-2`, dataset): built from it, high. The same phase diagnostic from MERRA-2's surface fields.
- PERSIANN-CDR (`persiann-cdr-daily`, dataset): built from it, high. UC Irvine's PERSIANN-CDR 3-hourly files are the Monthly's geostationary infrared estimate (60°N–S), calibrated to the GPROF microwave estimates; the GPCP team says V3.3 uses them before PERSIANN-CDR's own adjustment…
- TOVS precipitation (`tovs-precip`, dataset): direct input, high. Daily 1° precipitation estimates that NASA Goddard's Sounder Research Team (Joel Susskind) derives from HIRS2 and MSU sounding retrievals on NOAA polar orbiters; used poleward of 55° from January 1998 to August 2002…
- DMSP SSM/I and SSMIS (`ssmi-ssmis`, observing system): observing system, high. The Monthly's own microwave estimates: GPROF 2021 applied to SSM/I on DMSP F11 (1992–May 1995) and F13 (to December 2008), then SSMIS on F17 alone. They calibrate PERSIANN-CDR's infrared.
- GPCC (`gpcc`, dataset): indirect input, low. GPCC's V2022 Full Data analysis (1983–2020) and V2022 Monitoring Product (2021 on), corrected for wind loss (Legates and Willmott, with Fuchs et al. over northern Eurasia), are the gauge part of the Monthly. Gauges…
- MCTG climatology (`mctg`, dataset): indirect input, low. The University of Arizona's monthly climatology from CloudSat and the TRMM and GPM combined radar–radiometer products; its climatological ratios adjust the Monthly's satellite estimates, so it affects the daily…

## What depends on it directly

- Scaling to the monthly (`gpcp-daily-monthly-scaling`, processing step): direct input, high
- TOVS/AIRS calibrated to IMERG (`gpcp-daily-sounder-calibration`, processing step): direct input, high

## Datasets downstream

1 dataset(s) depend on it directly or through a chain of high dependencies: GPCP Daily V3.3 (`gpcp-daily`).
Leaving out paths through a processing step (the page's cascade view): 0.

Strengths are derived from the kind of relationship, not judged by a person. See https://harborlighttech.github.io/agu-precipitation-dataset-resilience/llm/workshop/interpret.md.
