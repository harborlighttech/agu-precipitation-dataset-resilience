# KuPR Level 1B standard product (calibrated Ku-band received power)

Dataset in the workshop graph. Id `dpr-kupr-l1b`. Short name: KuPR Level 1B.

- Owner: JAXA

## Scores

No R* or UReDI assessment is recorded for this dataset.

## What it depends on

- GPM DPR (KuPR and KaPR) (`gpm-dpr`, instrument): instrument, high. Two co-aligned radars built by JAXA and NICT: the KuPR (13.6 GHz, 49 footprints of about 5 km, a 245 km swath, 278 km since the 2023 boost) and the KaPR (35.5 GHz), whose beams match the central Ku beams; since 21…
- SRTM elevation (`srtm-dem`, dataset): indirect input, low. The SRTM-30 elevation model and the SRTM-based land/ocean flag, carried in the Level 1B products, which the preparation module uses to find the surface and the clutter-free bottom.

## What depends on it directly

- GPM 2A-Ku (`gpm-2aku`, dataset): direct input, high

## Datasets downstream

7 dataset(s) depend on it directly or through a chain of high dependencies: CHIRPS v3 Daily (`chirps-v3-daily`), CORRA (`corra`), GPCP Daily V3.3 (`gpcp-daily`), GPM 2A-DPR (`gpm-2adpr`), GPM 2A-Ku (`gpm-2aku`), GPM Level 3 radar products (`gpm-dpr-level3`), IMERG Late V07 (`imerg-late-run`).
Leaving out paths through a processing step (the page's cascade view): 1.

Strengths are derived from the kind of relationship, not judged by a person. See https://harborlighttech.github.io/agu-precipitation-dataset-resilience/llm/workshop/interpret.md.
