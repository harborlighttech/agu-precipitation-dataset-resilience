# Real workshop data: what was built

Built 2026-12-15 after Adam accepted the criticality table. Decisions are in `real-data-decisions.md` and `real-data-decisions-2-fields.md`.

## Built
- `data/precip.jsonld` (4.3 MB): the workshop graph. 963 records on the map (179 datasets, 343 people, 104 organizations, 161 instruments, 18 platforms, 114 processing steps, 23 observing systems, 14 observing networks, 7 reference sources), 677 dependencies, 245 plain links, 1,439 link claims, 120 reviews (22 R* and 35 UReDI web-research suggestions, 32 R* and 31 UReDI scorer forms) from 19 scorers.
- `data/precip-evidence.jsonld` (5.4 MB): 2,579 evidence items, 665 gap items, 144 research runs with 8,593 source citations, gaps notes and data-flow sections.
- `tools/export_to_jsonld.py`: rebuilds both from a dataset-export folder and an all-scores folder. The secret key is read from the environment variable `PDR_ID_KEY` or `--key-file`; it is not in this repository.
- Vocabulary: 28 classes and 585 properties (`ontology/`).
- Crosswalk: `crosswalk/workshop.html` and `workshop.csv`, from `tools/ontology/export_map.txt`.
- Page: opens on the workshop graph; "Graph" switches to the synthetic data; "R* shown as" and "Scorer experience" set how scorers' R* scores are combined; the panel lists every R* and UReDI assessment; four new entity types with icons.

## How ids are made
- Datasets with a DOI use the DOI address. Everything else that is not a person: `urn:org:agu:precip-dataset-risk:{concept}:{uuid5 of the export's entity id}`.
- People and scorers: the uuid is the first 16 bytes of HMAC-SHA256(key, "person/<export person id>" or "scorer/<scorer ID>"), marked as UUID version 8. People named only in a dataset's metadata use a slug of the name as the id input, so they match the network's person id where the spelling is the same.
- Scorer reviews also have keyed ids, so a review id does not reveal the scorer ID.

## Choices made while building that Adam has not confirmed
- A dataset handed on to a maintainer or access service: the dataset depends on that organization, although the export draws the link from the dataset outward.
- Leads named in a dataset's metadata get a "Lead" dependency (high, derived) when the network has no link for that pair; contributors named only there are plain `schema:contributor` links.
- 137 people are named only in metadata. Some are probably the same person as a network node under a different spelling; they are separate nodes.
- Linking properties added: hasFileFormat, hasVersion, hasRelatedProduct, hasMetadataFollowUp, hasLinkClaim, claimSource, claimTarget, claimedFor, hasCondition, listedArchive, describedArchive, rstarRepository, criticalityBasis, and the plain-link properties relatedTo, companionOf, predecessor, formerTeamMember, mirroredAt.
- Each instrument category of each dataset is its own Instrument record (161 instrument records), as chosen; many are near-duplicates such as "Rain gauges".
- Expert filter on the page: a graph with no experience recorded (the synthetic one) is not filtered.
- Of a research source, only the title, address and author organization are kept.

## Privacy checks run on the two files
- No scorer ID appears. No name, email or ORCID was read from the score files.
- 10 scorer names, 3 scorer ORCIDs and 1 scorer email do appear, because those scorers are also dataset team members and the export's own text names them. 2 scorer notes contain a scorer's name.
- 35 distinct email addresses appear, all from the export's own text (mostly contact mailboxes, some personal work addresses).
- No person node carries a real name in its name fields. Free text is kept as written, so the graph is pseudonymized, not anonymous.

## Not done yet
- Regenerating the synthetic data on the real R* framework and updating the Google Sheet's R* columns.
- AI-assistant text files (`llms.txt`, `llm/`) for the workshop graph: they summarize the synthetic graph only, though `llms.txt` points to the workshop files.

## Update, 16 December 2026: second scores file

- Rebuilt from `all-scores_20261216T133239Z` with the same export (v1.1) and the same key. The format is unchanged (precip-scoring-record 3.0), so the converter needed no change.
- The file holds everything the first one did plus 39 new forms: 102 forms in all (45 R* scoring page, 23 R* calculator, 34 UReDI), from 23 scorers (was 19), on 34 datasets (was 24). One earlier form was resubmitted with the same scores and replaces the earlier copy under the same id.
- No id changed: the rebuilt graph keeps every earlier node id and adds 39 reviews and 4 scorers.
- One new scorer saved the R* scoring page for 32 datasets; 28 of those have no composite score (7 blank, 10 holding only the untouched web-research prefill, 11 with some answers of the scorer's own). Decision: keep all 28, as "not scored" assessments, the same as the first load.
- Five new forms give the scorer two experience levels. Decision: the "Scorer experience" filter counts such a form in both groups.
- Result: 25 datasets have a scored R* assessment (was 20). By the median: 1 in Mirror now, 14 in Stabilize and mirror, 10 in Monitor.
- Privacy check repeated: no scorer ID in either file; scorer names that appear (13) all come from the export's own text, none from the score files.

## Update, 16 December 2026: text files for AI assistants

- `tools/build_llm_workshop.py` writes `llm/workshop/` from `data/precip.jsonld`: overview, interpret, datasets, scores, dependencies, criticality, other-records, one file per dataset (179), and a compact graph.json. `tools/build_llm_files.py` calls it and lists the workshop files first in `llms.txt`, `llms-full.txt` and the sitemap.
- The files use the page's rules (median for the single R* value, tiers, high dependencies followed) and were checked against the page for all 963 records: downstream counts, direct dependents, R* and UReDI values and cascade counts agree.
- Notes on a dependency that involves a person are left out, so no descriptive text sits beside a pseudonym. Other notes are shortened to about 220 characters.
- The "Ask AI" prompt now says which graph the visitor is looking at, and offers workshop questions when the workshop graph is shown.
