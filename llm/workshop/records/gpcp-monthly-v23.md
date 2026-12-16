# GPCP Monthly V2.3 satellite–gauge analysis (2.5°; V2.2 before it)

Dataset in the workshop graph. Id `gpcp-monthly-v23`. Short name: GPCP V2.3 Monthly.

- Owner: GPCP; NOAA NCEI archives it

## Scores

No R* or UReDI assessment is recorded for this dataset.

## What it depends on

- DMSP SSM/I and SSMIS (`ssmi-ssmis`, observing system): observing system, high. GPCP v2.3's microwave estimates: SSM/I on DMSP F08, F11 and F13 (1987–2008), then SSMIS on F17 alone. PERSIANN-CDR itself uses no microwave data.
- Geostationary IR satellites (`geostationary-ir-satellites`, observing system): observing system, high. The GOES, Meteosat, GMS (later MTSAT and Himawari) and FY-2 series; GridSat-B1's file headers name 36 satellites from 1983 to 2026. Their infrared also makes GPCP's geostationary estimates.
- AIRS V6 precipitation (`airs-precip`, dataset): indirect input, low. GPCP v2.3's sounder estimates from January 2003 (infrared only from September 2016).
- GPCC (`gpcc`, dataset): indirect input, low. GPCP's gauge part: its satellite estimates are adjusted to GPCC's gauge analyses, so PERSIANN-CDR isn't independent of gauges.
- TOVS precipitation (`tovs-precip`, dataset): indirect input, low. GPCP v2.3's sounder estimates until December 2002.

## What depends on it directly

- GPCP bias adjustment (`persiann-cdr-gpcp-adjustment`, processing step): direct input, high

## Datasets downstream

5 dataset(s) depend on it directly or through a chain of high dependencies: CHIRPS v3 Daily (`chirps-v3-daily`), GPCP Daily V3.3 (`gpcp-daily`), GPCP V3.3 Monthly (`gpcp-monthly-v33`), IMERG Late V07 (`imerg-late-run`), PERSIANN-CDR (`persiann-cdr-daily`).
Leaving out paths through a processing step (the page's cascade view): 0.

Strengths are derived from the kind of relationship, not judged by a person. See https://harborlighttech.github.io/agu-precipitation-dataset-resilience/llm/workshop/interpret.md.
