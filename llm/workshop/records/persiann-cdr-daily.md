# PERSIANN-CDR v1r1 Daily

Dataset in the workshop graph. Id `persiann-cdr-daily`. Short name: PERSIANN-CDR; PERSIANN-CDR Daily.

A NOAA climate data record of daily precipitation for 60°S–60°N from 1983 on. An artificial neural network estimates rain from geostationary infrared imagery (GridSat-B1), and the estimates are bias-adjusted to GPCP monthly totals. It is produced by the Center for Hydrometeorology and Remote Sensing (CHRS), University of California, Irvine, and archived and distributed by NOAA NCEI.

- Kind: Gridded satellite-derived precipitation estimates
- Owner: UC Irvine CHRS
- Curator: UC Irvine CHRS (PI: Soroosh Sorooshian); NOAA National Centers for Environmental Information (NCEI); NOAA NCEI; Data curator and archive steward
- Archive: NOAA NCEI
- Provider: UC Irvine CHRS (producer); NOAA NCEI (archive and distributor)
- Version: Version 1, Revision 1 (v01r01)
- Period of record: 1 Jan 1983 - Present
- Update status: Ongoing; updated quarterly, about three months behind real time (latest data 31 Jul 2026, posted 13 Oct 2026).
- Precipitation basis: Geostationary IR, bias-adjusted to GPCP monthly (satellite and gauge)
- Coverage: Quasi-global
- Spatial resolution: 0.25°; 0.25° × 0.25°
- Temporal resolution: Daily (monthly/yearly aggregations also distributed by CHRS)
- Notes: Daily precipitation estimated from geostationary infrared imagery (GridSat-B1) by an artificial neural network pretrained on NCEP Stage IV, then bias-adjusted month by month to GPCP monthly (v2.2 in files through mid-2015, v2.3 from July 2015 on, as the file headers name them). Long satellite-based record, useful in gauge-sparse regions. Produced at UC Irvine CHRS; archived and distributed by NOAA NCEI.
- DOI: https://doi.org/10.7289/V51V5BWQ

## Scores

- R* (0–100, higher = more vulnerable): 51.5. Median 51.5, tier Stabilize and mirror.
- UReDI priority (0–100, higher = higher priority): none. No scored assessment.

| Framework | Source | Scorer | Experience | Score | Tier | D | P | RRS | DIRS | Date |
|---|---|---|---|---|---|---|---|---|---|---|
| R* | Web-research suggestion | not a scorer |  | not scored (not counted) |  |  |  |  |  | 2026-12-15 |
| UReDI | Web-research suggestion | not a scorer |  | not scored (not counted) |  |  |  |  |  | 2026-12-15 |
| R* | R* Vulnerability Scoring page | Scorer A6E0 | never used | not scored |  |  |  |  |  | 2026-12-15 |
| R* | R* Scoring Calculator | Scorer 4A87 | expert | 51.5 | Stabilize & Mirror | 50 | 15 | 0 | 70 | 2026-12-15 |
| UReDI | UReDI Calculator | Scorer 4A87 | expert | not scored |  |  |  |  |  | 2026-12-15 |

## What it depends on

- NOAA NCEI (`noaa-ncei`, archive): maintained and distributed by, high. The archive of record and official distributor, within the NOAA CDR Program: HTTPS, THREDDS, ERDDAP and its cloud copies (to 31 July 2026 when checked).
- NOAA CDR Program (`noaa-cdr-program`, organization): main funder, high. Funded the record's development (2009–2014) through a CICS sub-award to UC Irvine; what pays for production now isn't published.
- UC Irvine CHRS (`uci-chrs`, organization): maintained and distributed by, high. CHRS serves its own copy, with monthly and yearly sums, on its Data Portal and FTP server.
- Person 81A7 (`person-81a74a6f`, person): lead, high
- Daily accumulation (`persiann-cdr-daily-sum`, processing step): processing method, high. The adjusted 3-hourly estimates are summed to daily totals (00–24 UTC) and written as netCDF.
- CPC Unified (`cpc-unified`, dataset): validated against, medium. Its frequency distribution over the contiguous US is compared with CPC's gauge analysis; NCEI's guide says evaluation against CPC Unified and Stage IV is ongoing.
- GPCP 1DD V1.3 (`gpcp-1dd-v13`, dataset): validated against, medium. GPCP's 1° daily product is used to evaluate PERSIANN-CDR and to choose its noise threshold and adjustment cap.
- Person 0156 (`person-0156b764`, person): oversees the team, medium
- GridSat-B1 (`gridsat-b1`, dataset): indirect input, low. NOAA NCEI's intercalibrated geostationary infrared archive: the infrared behind PERSIANN-CDR, and IMERG's infrared from 1998 to 6 February 2000. When HIRS, its calibration source, ended in 2024, V3.3 production…
- Stage IV (`stage-iv`, dataset): historical source, low. The PERSIANN network was pretrained on NCEP Stage IV hourly radar–gauge precipitation and its parameters then kept fixed for the whole record (Ashouri et al. 2015; the period and region used aren't published). Stage…
- NCEI ERDDAP (`ncei-erddap`, organization): access service, low. Gridded access and subsetting (cdr_persiann_by_time_lon_lat); its metadata carries each file's creator and input files.
- NCEI THREDDS (`ncei-thredds`, organization): access service, low. NCEI's THREDDS catalogue of the daily files.

## What depends on it directly

- GPCP V3.3 Monthly (`gpcp-monthly-v33`, dataset): built from it, high
- IMERG Late V07 (`imerg-late-run`, dataset): built from it, high
- GPCP Daily V3.3 (`gpcp-daily`, dataset): indirect input, low
- PDIR-Now IR estimates (`imerg-pdir`, processing step): secondary input, low

## Datasets downstream

4 dataset(s) depend on it directly or through a chain of high dependencies: CHIRPS v3 Daily (`chirps-v3-daily`), GPCP Daily V3.3 (`gpcp-daily`), GPCP V3.3 Monthly (`gpcp-monthly-v33`), IMERG Late V07 (`imerg-late-run`).
Leaving out paths through a processing step (the page's cascade view): 4.

Strengths are derived from the kind of relationship, not judged by a person. See https://harborlighttech.github.io/agu-precipitation-dataset-resilience/llm/workshop/interpret.md.
