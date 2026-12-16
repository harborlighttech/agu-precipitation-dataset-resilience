# PERSIANN V3: Precipitation Estimation from Remotely Sensed Information using ANNs

Dataset in the workshop graph. Id `persiann-v3`. Short name: PERSIANN V3; PUnet; PERSIANN-U-Net.

Quasi-global (60°S–60°N) precipitation estimates on a 0.04° grid from geostationary infrared imagery. A U-Net deep-learning model, trained on IMERG V07 Final for 2016–2021, works on one global image at a time, so there are no tiles to blend. The model estimates every 30 minutes; CHRS's server offers hourly, 3-hourly, 6-hourly, daily, monthly and yearly accumulations from 7 February 2000, as gzip-compressed binary grids.

- Kind: Gridded satellite-derived precipitation estimates
- Curator: UC Irvine CHRS (data contact: Phu Nguyen, CHRS Associate Director); Center for Hydrometeorology and Remote Sensing (CHRS); University of California, Irvine; Develops and maintains PERSIANN V3
- Archive: UC Irvine CHRS (its own data server, persiann.eng.uci.edu)
- Provider: Center for Hydrometeorology and Remote Sensing (CHRS), University of California, Irvine (producer and distributor)
- Version: V3
- Period of record: 7 Feb 2000 - Present
- Update status: Ongoing: new files every day, about one day behind (checked 11 Dec 2026). A CHRS research product, shown in CHRS's iRain viewer.
- Precipitation basis: Satellite: geostationary IR only, estimated by a U-Net deep-learning model trained on IMERG V07 Final
- Coverage: Quasi-global
- Spatial resolution: 0.04° (about 4 km); 0.04° × 0.04° (about 4.4 km at the equator)
- Temporal resolution: Hourly files (the model estimates every 30 minutes); also 3-hourly, 6-hourly, daily, monthly and yearly
- Notes: Quasi-global precipitation estimates on a 0.04° grid from the Center for Hydrometeorology and Remote Sensing (CHRS) at UC Irvine, also called PUnet. A U-Net deep-learning model estimates rain from geostationary infrared imagery and a monthly climatology; it was trained on NASA's IMERG V07 Final (2016–2021). Files run from February 2000 and are added every day, about a day behind. The methods paper is Nguyen et al. (2026), 10.1175/JHM-D-25-0162.1.

It is not PERSIANN-CDR, which is daily at 0.25° from 1983, bias-adjusted to GPCP monthly and archived at NOAA NCEI with a DOI. PERSIANN V3 has no DOI, uses no gauge or microwave data directly, and is served only from CHRS's own server as gzip binary files; the CHRS Data Portal does not list it (December 2026). The file dates show the 2000–2025 files were rewritten in May 2026, and some years again in October 2026, with no version notes.

## Scores

- R* (0–100, higher = more vulnerable): 20. Median 20, tier Monitor.
- UReDI priority (0–100, higher = higher priority): none. No scored assessment.

| Framework | Source | Scorer | Experience | Score | Tier | D | P | RRS | DIRS | Date |
|---|---|---|---|---|---|---|---|---|---|---|
| UReDI | Web-research suggestion | not a scorer |  | not scored (not counted) |  |  |  |  |  | 2026-12-15 |
| R* | R* Vulnerability Scoring page | Scorer A6E0 | never used | not scored |  |  |  |  |  | 2026-12-15 |
| R* | R* Scoring Calculator | Scorer 4A87 | expert | 20 | Monitor | 0 | 0 | 0 | 0 | 2026-12-14 |
| UReDI | UReDI Calculator | Scorer 4A87 | expert | not scored |  |  |  |  |  | 2026-12-15 |

## What it depends on

- Person 530B (`person-530b7c66`, person): lead, high

## What depends on it directly

Nothing recorded.

## Datasets downstream

No dataset is recorded as depending on it.


Strengths are derived from the kind of relationship, not judged by a person. See https://harborlighttech.github.io/agu-precipitation-dataset-resilience/llm/workshop/interpret.md.
