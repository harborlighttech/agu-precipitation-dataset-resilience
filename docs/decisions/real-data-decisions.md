# Real workshop data: decisions for loading it into the graph

Started 2026-12-15. Adam supplied three zips from the NYCE precipitation workshop's scoring site: the dataset export (format `precip-dataset-export` 1.1: 35 datasets, 14 archives, 3 instrument groups, `connections.json` with 641 entities and 1,375 links, 2,579 R* evidence items), all scores (39 scoring records, 19 scorers, 24 datasets, 32 R* forms, 31 UReDI forms) and the score schemas. New zips will arrive over time, so everything must be repeatable. The graph was built from these decisions on 2026-12-15; see `real-data-build-notes.md`.

## Decided so far

**Privacy and identifiers**
- Team people (206 in the network, plus leads and contributors named in the metadata) are pseudonymized: role labels, no names on the nodes.
- Scorers appear by ID and experience level only: no name, email or ORCID. Curator emails are not published.
- IDs must be stable from one zip to the next. Non-person entities: UUID version 5 from the export's own entity id (for example `ghcn-daily`), in the existing URN scheme. People and scorers: a keyed UUID (secret key plus the export person id or scorer ID). Adam supplies and keeps the key; it is never written to this repository or to the project docs.
- Free text is kept as written, including text that names team members (359 of 2,579 evidence items, 84 of 1,224 link notes, 13 of 35 curator fields). Scorers' free-text notes are all published. Consequence Adam accepted: a pseudonymized person can often be re-identified from the text around them.

**Shape of the site**
- Two graph files with a switch on the page; the real data opens first. The synthetic data is always kept.
- The synthetic data is regenerated on the real R* framework (v2.0: 19 conditions, tiers Mirror now / Stabilize and mirror / Monitor; DIRS is "Dependent infrastructure resilience").
- All 641 entities go in, including the 129 datasets outside the 35.
- Evidence items, gap items and research runs go in a separate linked JSON-LD file, not the main graph.

**Assessments**
- Every assessment is kept as its own review: the web-research suggestion and each scorer's form (both R* pages, and UReDI).
- No fixed headline R*. The page lets the viewer choose how to consolidate (mean, median and so on).
- UReDI goes in in full and is added to the schema.

**New classes**

| Class | Parent | For |
|---|---|---|
| ProcessingStep | schema:Intangible | the 114 "algorithm" entities: a method or stage in making a dataset |
| ObservingSystem | schema:Thing | the 23 observing systems |
| ObservingNetwork | schema:Thing | the 17 station networks |
| ReferenceSource | schema:CreativeWork | the 7 things a dataset is checked against |

Funders: one Organization node, also typed schema:FundingAgency when any link says it funds something.

**Links**
- Plain links (not dependencies): related, companion dataset, predecessor, earlier version, former team member, mirror, contributor. Every other relation type is a dependency.
- Criticality is derived from the relation type (see the table in part 2) and marked as derived, not assessed.
- Dependencies use the flow chain where it exists and the hub link for everything else; no link is counted twice.

## Status
- Field-by-field rounds are finished; see `real-data-decisions-2-fields.md`.
- The secret key has been supplied. It is held outside the repository and the project docs.
- Adam accepted the derived-criticality table in part 2 on 2026-12-15, and the graph was built: `data/precip.jsonld` and `data/precip-evidence.jsonld`.
