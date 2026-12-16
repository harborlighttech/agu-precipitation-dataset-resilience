# Workshop graph: overview

REAL DATA from a workshop, not the synthetic test graph. All the metadata used for this knowledge graph came from research done by Lynne Merchant.

Source: precip-dataset-export 1.1, export dated 2026-12-15. People are pseudonymized.

## Counts

- Dataset: 179
- Person: 343
- Organization: 90
- Archive: 14
- Instrument: 161
- Platform: 18
- Processing step: 114
- Observing system: 23
- Observing network: 14
- Reference source: 7
- Dependencies: 677 (514 rated high and followed when counting what is downstream)
- Assessments: 159 (57 web-research suggestions, which are never counted; the rest from 23 scorers)
- Datasets with a scored R*: 25. With a scored UReDI: 17.
- R* tiers by median: Mirror now 1, Stabilize and mirror 14, Monitor 10. The other 154 datasets have no R* score.

## Datasets ranked by R* (median of the scored assessments; higher = more vulnerable)

Report every value, not only the median: scorers often disagree.

| Dataset | Id | All R* values | Median | Tier | All UReDI values |
|---|---|---|---|---|---|
| [GV Pacific Island series](https://harborlighttech.github.io/agu-precipitation-dataset-resilience/llm/workshop/records/gv-pacific-island.md) | `gv-pacific-island` | 70 | 70 | Mirror now | none |
| [Stage IV](https://harborlighttech.github.io/agu-precipitation-dataset-resilience/llm/workshop/records/stage4-qpe.md) | `stage4-qpe` | 68 | 68 | Stabilize and mirror | 29 |
| [MERRA-2](https://harborlighttech.github.io/agu-precipitation-dataset-resilience/llm/workshop/records/merra-2.md) | `merra-2` | 50.5, 64 | 57.3 | Stabilize and mirror | 38, 38 |
| [USCRN](https://harborlighttech.github.io/agu-precipitation-dataset-resilience/llm/workshop/records/uscrn-daily.md) | `uscrn-daily` | 57 | 57 | Stabilize and mirror | 29 |
| [GPCP Daily V3.3](https://harborlighttech.github.io/agu-precipitation-dataset-resilience/llm/workshop/records/gpcp-daily.md) | `gpcp-daily` | 33, 55.5, 90 | 55.5 | Stabilize and mirror | none |
| [CoCoRaHS](https://harborlighttech.github.io/agu-precipitation-dataset-resilience/llm/workshop/records/cocorahs.md) | `cocorahs` | 52 | 52 | Stabilize and mirror | 38, 38 |
| [PERSIANN-CDR](https://harborlighttech.github.io/agu-precipitation-dataset-resilience/llm/workshop/records/persiann-cdr-daily.md) | `persiann-cdr-daily` | 51.5 | 51.5 | Stabilize and mirror | none |
| [ASOS](https://harborlighttech.github.io/agu-precipitation-dataset-resilience/llm/workshop/records/asos.md) | `asos` | 48.5 | 48.5 | Stabilize and mirror | 38 |
| [nClimGrid-Daily](https://harborlighttech.github.io/agu-precipitation-dataset-resilience/llm/workshop/records/nclimgrid-daily.md) | `nclimgrid-daily` | 47 | 47 | Stabilize and mirror | 13 |
| [CMAP](https://harborlighttech.github.io/agu-precipitation-dataset-resilience/llm/workshop/records/cmap.md) | `cmap` | 45 | 45 | Stabilize and mirror | 29 |
| [PRISM](https://harborlighttech.github.io/agu-precipitation-dataset-resilience/llm/workshop/records/prism.md) | `prism` | 42.5 | 42.5 | Stabilize and mirror | 29 |
| [CHIRPS v3 Daily](https://harborlighttech.github.io/agu-precipitation-dataset-resilience/llm/workshop/records/chirps-v3-daily.md) | `chirps-v3-daily` | 41.5 | 41.5 | Stabilize and mirror | 38 |
| [GridSat-B1](https://harborlighttech.github.io/agu-precipitation-dataset-resilience/llm/workshop/records/gridsat.md) | `gridsat` | 41.5 | 41.5 | Stabilize and mirror | 19 |
| [AORC](https://harborlighttech.github.io/agu-precipitation-dataset-resilience/llm/workshop/records/aorc.md) | `aorc` | 39.5, 42.5 | 41 | Stabilize and mirror | 14, 29 |
| [COOP HPD v2](https://harborlighttech.github.io/agu-precipitation-dataset-resilience/llm/workshop/records/hpd.md) | `hpd` | 40.5 | 40.5 | Stabilize and mirror | 13 |
| [CMORPH-CDR](https://harborlighttech.github.io/agu-precipitation-dataset-resilience/llm/workshop/records/cmorph-cdr.md) | `cmorph-cdr` | 28, 38.5 | 33.3 | Monitor | 19 |
| [GHCNm](https://harborlighttech.github.io/agu-precipitation-dataset-resilience/llm/workshop/records/ghcn-m.md) | `ghcn-m` | 33 | 33 | Monitor | 13 |
| [PREC](https://harborlighttech.github.io/agu-precipitation-dataset-resilience/llm/workshop/records/prec.md) | `prec` | 32 | 32 | Monitor | none |
| [GHCN-Daily](https://harborlighttech.github.io/agu-precipitation-dataset-resilience/llm/workshop/records/ghcn-daily.md) | `ghcn-daily` | 24.5, 38 | 31.3 | Monitor | 29, 38 |
| [IMERG Late V07](https://harborlighttech.github.io/agu-precipitation-dataset-resilience/llm/workshop/records/imerg-late-run.md) | `imerg-late-run` | 21, 38.5 | 29.8 | Monitor | 19, 19 |
| [TMPA](https://harborlighttech.github.io/agu-precipitation-dataset-resilience/llm/workshop/records/tmpa.md) | `tmpa` | 27.5 | 27.5 | Monitor | none |
| [CPC Unified](https://harborlighttech.github.io/agu-precipitation-dataset-resilience/llm/workshop/records/cpc-unified.md) | `cpc-unified` | 27, 27 | 27 | Monitor | 19, 19 |
| [GPM 2A-DPR](https://harborlighttech.github.io/agu-precipitation-dataset-resilience/llm/workshop/records/gpm-2adpr.md) | `gpm-2adpr` | 20 | 20 | Monitor | none |
| [PERSIANN V3](https://harborlighttech.github.io/agu-precipitation-dataset-resilience/llm/workshop/records/persiann-v3.md) | `persiann-v3` | 20 | 20 | Monitor | none |
| [GV-MRMS](https://harborlighttech.github.io/agu-precipitation-dataset-resilience/llm/workshop/records/gv-mrms.md) | `gv-mrms` | 19 | 19 | Monitor | none |

## Records the most datasets depend on

Datasets downstream = datasets that depend on the record directly or through a chain of high dependencies.

| Record | Id | Type | Datasets downstream | Direct dependents |
|---|---|---|---|---|
| Weighing precipitation gauges | `weighing-gauge` | Instrument | 37 | 5 |
| NOAA NWS | `noaa-nws` | Organization | 36 | 7 |
| Manual rain gauges | `manual-rain-gauge` | Instrument | 31 | 3 |
| COOP | `coop` | Observing network | 30 | 7 |
| NOAA NCEI | `noaa-ncei` | Archive | 29 | 7 |
| Mexico's SMN stations | `mexico-smn-stations` | Observing network | 26 | 2 |
| AWPAG firmware filtering | `asos-awpag-firmware` | Processing step | 23 | 1 |
| DCP and ACU processing and QC | `asos-acu` | Processing step | 23 | 1 |
| DoD | `dod` | Organization | 23 | 1 |
| FAA | `faa` | Organization | 23 | 1 |
| Freezing rain detection (ABF) | `asos-freezing-rain-detection` | Processing step | 23 | 1 |
| Freezing rain sensor | `asos-freezing-rain-sensor` | Instrument | 23 | 1 |
| NWS monitoring and review | `asos-nws-monitoring` | Processing step | 23 | 1 |
| Person 0AC5 | `person-0ac5d373` | Person | 23 | 2 |
| Person 70A2 | `person-70a20c2d` | Person | 23 | 1 |
| Person C847 | `person-c847369e` | Person | 23 | 1 |
| Precipitation type and intensity | `asos-precip-identification` | Processing step | 23 | 1 |
| Precipitation validation | `asos-precip-validation` | Processing step | 23 | 1 |
| Present weather sensor (LEDWI) | `asos-ledwi` | Instrument | 23 | 1 |
| Reports and summaries | `asos-reporting` | Processing step | 23 | 1 |
| Tipping-bucket high-rate correction | `asos-htb-correction` | Processing step | 23 | 1 |
| Tipping-bucket rain gauges | `tipping-bucket-gauge` | Instrument | 23 | 3 |
| ASOS | `asos` | Dataset | 22 | 10 |
| NOAA OAR | `noaa-oar` | Organization | 19 | 2 |
| CR3000 datalogger | `campbell-cr3000` | Instrument | 18 | 1 |
| CoCoRaHS observing procedures | `cocorahs-observing-procedures` | Processing step | 18 | 1 |
| Colorado Climate Center | `colorado-climate-center` | Organization | 18 | 1 |
| Daily manual review | `cocorahs-daily-review` | Processing step | 18 | 1 |
| Daily totals (24-hour LST day) | `uscrn-daily-aggregation` | Processing step | 18 | 1 |
| Data-entry checks | `cocorahs-entry-checks` | Processing step | 18 | 1 |

Full list: https://harborlighttech.github.io/agu-precipitation-dataset-resilience/llm/workshop/criticality.md. How to read all this: https://harborlighttech.github.io/agu-precipitation-dataset-resilience/llm/workshop/interpret.md.
