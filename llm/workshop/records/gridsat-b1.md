# GridSat-B1 geostationary infrared archive (3-hourly, 1981–)

Dataset in the workshop graph. Id `gridsat-b1`. Short name: GridSat-B1.

- Owner: NOAA NCEI

## Scores

No R* or UReDI assessment is recorded for this dataset.

## What it depends on

- Geostationary IR satellites (`geostationary-ir-satellites`, observing system): observing system, high. The thermal infrared imagers of the geostationary weather satellites (GOES, Meteosat, Himawari and others), whose cloud-top brightness temperatures make both infrared archives.
- ISCCP B1 (`isccp-b1`, dataset): indirect input, low. The historical archive of geostationary observations, collected for the International Satellite Cloud Climatology Project, from which GridSat-B1 is gridded and intercalibrated. Its gap over the Indian Ocean before…

## What depends on it directly

- Cold cloud duration (`chirps-ccd`, processing step): direct input, high
- Infrared preparation (`persiann-cdr-ir-prep`, processing step): direct input, high
- IMERG V07 Final (`imerg-v07-final`, dataset): indirect input, low
- PERSIANN-CDR (`persiann-cdr-daily`, dataset): indirect input, low

## Datasets downstream

5 dataset(s) depend on it directly or through a chain of high dependencies: CHIRPS v3 Daily (`chirps-v3-daily`), GPCP Daily V3.3 (`gpcp-daily`), GPCP V3.3 Monthly (`gpcp-monthly-v33`), IMERG Late V07 (`imerg-late-run`), PERSIANN-CDR (`persiann-cdr-daily`).
Leaving out paths through a processing step (the page's cascade view): 0.

Strengths are derived from the kind of relationship, not judged by a person. See https://harborlighttech.github.io/agu-precipitation-dataset-resilience/llm/workshop/interpret.md.
