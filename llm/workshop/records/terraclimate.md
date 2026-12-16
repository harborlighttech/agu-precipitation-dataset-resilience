# TerraClimate: Monthly Climate and Water Balance for Global Land

Dataset in the workshop graph. Id `terraclimate`. Short name: TerraClimate.

A high-resolution monthly climate and water-balance dataset for global land. It combines detailed climatologies with time-varying climate observations and reanalysis.

- Kind: Gridded dataset made from other gridded datasets (reanalysis anomalies on a climatology)
- Owner: Climatology Lab, UC Merced
- Curator: John T. Abatzoglou and Katherine C. Hegewisch, Climatology Lab, UC Merced; John T. Abatzoglou; Climatology Lab, University of California, Merced; Project leader and lead author
- Archive: Climatology Lab (UC Merced); Northwest Knowledge Network (University of Idaho)
- Provider: Climatology Lab, University of California, Merced
- Version: v1.1
- Period of record: 1950 - 2025 (v1.1); 1958 - 2024 in v1.0
- Update status: Ongoing, yearly: the v1.1 files (1950-2025) were rewritten on 14-15 November 2026, and the lab plans annual updates. v1.0 is frozen at December 2024 and now by request.
- Precipitation basis: Blended: reanalysis anomalies on a gauge-adjusted climatology (v1.1: ERA5 on CHELSA v2.1); v1.0 used station-based CRU TS with JRA-55 reanalysis
- Coverage: Global land
- Spatial resolution: 1/30° (about 3.7 km) in v1.1; 1/24° (about 4.6 km) in v1.0
- Temporal resolution: Monthly
- Notes: Monthly climate and water-balance data, including precipitation, made from other gridded datasets. v1.1 lays ERA5 monthly anomalies onto CHELSA v2.1 normals (CRU TS only corrects vapor pressure); v1.0 used WorldClim, CRU TS4.0 and JRA-55, and the lab advises against mixing the two. v1.1 is held only on the University of Idaho's THREDDS server. The DOI is for the original 1958-2015 release.
- DOI: https://doi.org/10.7923/G43J3B0R

## Scores

- R* (0–100, higher = more vulnerable): none. No scored assessment.
- UReDI priority (0–100, higher = higher priority): none. No scored assessment.

| Framework | Source | Scorer | Experience | Score | Tier | D | P | RRS | DIRS | Date |
|---|---|---|---|---|---|---|---|---|---|---|
| R* | Web-research suggestion | not a scorer |  | not scored (not counted) |  | 45 |  |  |  | 2026-12-15 |
| UReDI | Web-research suggestion | not a scorer |  | not scored (not counted) |  |  |  |  |  | 2026-12-15 |
| R* | R* Vulnerability Scoring page | Scorer A6E0 | never used | not scored |  | 45 |  |  |  | 2026-12-15 |

## What it depends on

- Climatology Lab (UC Merced) (`climatology-lab`, archive): produces it, high. John Abatzoglou's lab, now at UC Merced, makes v1.1 with its own MATLAB code (published on GitHub); v1.0 was made at the University of Idaho. The lab also keeps v1.0's files on an FTP server, by request.
- U. Idaho NKN (`uidaho-nkn`, archive): maintained and distributed by, high. The University of Idaho's shared THREDDS server holds the only copy of v1.1 found (the files rewritten 14–15 November 2026), and the v1.0 DOI record 10.7923/G43J3B0R.
- Person 5562 (`person-5562d26e`, person): team member, high
- Person 5D68 (`person-5d6890bb`, person): team member, high
- Climatologically aided interpolation (`tc-cai`, processing step): processing method, high. Climatologically aided interpolation: the ratios are interpolated (MATLAB interp2) to the 1/30° grid and multiplied onto the CHELSA normals. v1.0 used bilinear interpolation of the anomalies onto WorldClim. The…
- GHCN v2 (monthly) (`ghcn-v2`, dataset): validated against, medium. v1.0's precipitation was validated against 6,102 GHCN v2 monthly stations with 30 or more complete years in 1958–2015; many of them were used in WorldClim and CRU too, so the test wasn't fully independent. No v1.1…
- SNOTEL (`snotel`, observing network): validated against, medium. v1.0's precipitation was also checked against 503 quality-controlled SNOTEL stations in the western US mountains: median correlation 0.79, with a dry bias of about −30% across interior mountains.
- Climate Engine (`climate-engine`, organization): access service, low. Views of the Earth Engine copy (v1.0), with no copy of its own as far as its page says.
- Climate Toolbox (`climate-toolbox`, organization): access service, low. The lab's Climate Toolbox extracts v1.1 (1950–2025, marked "Experimental") as CSV for a point or area; whether it keeps its own copy isn't said. By late November 2026 it lists its funders as "Previously Funded by".
- Earth Engine research awards (`gee-research-awards`, organization): smaller funding route, low. The 2018 paper says v1.0 was "partially supported" by Earth Engine faculty research awards to Abatzoglou and Dobrowski. No grant or budget line names TerraClimate; v1.1 appears to ride on the lab's other projects and…
- TerraClimate FTP (v1.0) (`terraclimate-ftp`, organization): access service, low. Since February 2026 (re-dated 15 November 2026 at the v1.1 release) the v1.0 files are on an FTP server reached only by asking John Abatzoglou or Katherine Hegewisch; its host and address aren't published.

## What depends on it directly

- TerraClimate +2/+3 °C scenarios (`terraclimate-scenarios`, dataset): built from it, high

## Datasets downstream

1 dataset(s) depend on it directly or through a chain of high dependencies: TerraClimate +2/+3 °C scenarios (`terraclimate-scenarios`).
Leaving out paths through a processing step (the page's cascade view): 1.

Strengths are derived from the kind of relationship, not judged by a person. See https://harborlighttech.github.io/agu-precipitation-dataset-resilience/llm/workshop/interpret.md.
