# GHCNm: Global Historical Climatology Network Monthly Precipitation

Dataset in the workshop graph. Id `ghcn-m`. Short name: GHCNm; GHCN-M; GHCN-Monthly; GMP4.

A worldwide collection of monthly precipitation totals from land stations, with measurement, quality-control and source flags. Version 4 has about five times as many stations as Version 2, mainly by adding monthly totals summed from GHCN-Daily, which are now its main source. It merges records from the same place with fixed rules and adds 18 new quality checks. NCEI reprocesses the whole record each month.

- Kind: Station observations (point data, not gridded)
- Curator: Scott Applequist, NOAA NCEI (dataset point of contact); NOAA National Centers for Environmental Information (NCEI); NOAA NESDIS; Maintains the dataset
- Archive: NOAA NCEI; Figshare (published copy to November 2023)
- Provider: NOAA National Centers for Environmental Information (NCEI)
- Version: Version 4 (beta; files named v4.00.00)
- Period of record: 1697 - Present
- Update status: Ongoing: NCEI rebuilds the whole record each month, in the first week (the 4 December 2026 file has data through November 2026). NCEI's product page still calls Version 4 precipitation a beta release.
- Precipitation basis: Gauge-based (station rain gauges: monthly totals summed from GHCN-Daily, with monthly-total sources where daily values are missing)
- Coverage: Global land
- Spatial resolution: Station points (no fixed grid); Station points; variable and irregular
- Temporal resolution: Monthly
- Notes: Monthly precipitation totals for more than 120,000 land stations worldwide, more than 33,000 of them still reporting, from NOAA's National Centers for Environmental Information (NCEI). Most monthly totals are sums of GHCN-Daily values; other monthly-total collections fill in where there are no daily values. Each value has measurement, quality-control and source flags. The earliest values are from Kew, England, in 1697; each station's record length differs.

This is the precipitation product of GHCNm Version 4, separate from the better-known GHCNm temperature dataset; the version number skipped 3 to match the temperature product. DOI 10.25921/67zp-5m03 is the precipitation dataset's. NCEI's product page still calls it a beta release, and its metadata record lists its status as "Complete" although it is updated every month. Not a gridded product.
- DOI: https://doi.org/10.25921/67zp-5m03

## Scores

- R* (0–100, higher = more vulnerable): 33. Median 33, tier Monitor.
- UReDI priority (0–100, higher = higher priority): 13. Median 13.

| Framework | Source | Scorer | Experience | Score | Tier | D | P | RRS | DIRS | Date |
|---|---|---|---|---|---|---|---|---|---|---|
| UReDI | Web-research suggestion | not a scorer |  | not scored (not counted) |  |  |  |  |  | 2026-12-15 |
| R* | R* Scoring Calculator | Scorer 322B | expert | 33 | Monitor | 20 | 50 | 80 | 60 | 2026-12-15 |
| UReDI | UReDI Calculator | Scorer 322B | expert | 13 | Low Priority |  |  |  |  | 2026-12-15 |
| R* | R* Vulnerability Scoring page | Scorer A6E0 | never used | not scored |  |  |  |  |  | 2026-12-15 |

## What it depends on

- Person DB7F (`person-db7f5a96`, person): lead, high

## What depends on it directly

Nothing recorded.

## Datasets downstream

No dataset is recorded as depending on it.


Strengths are derived from the kind of relationship, not judged by a person. See https://harborlighttech.github.io/agu-precipitation-dataset-resilience/llm/workshop/interpret.md.
