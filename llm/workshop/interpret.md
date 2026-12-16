# How to interpret the workshop graph

All the metadata used for this knowledge graph came from research done by Lynne Merchant.

## What this is
- Real precipitation datasets assessed at a workshop, with the people, organizations, archives, instruments, platforms, processing steps, observing systems and networks, and reference sources they are linked to.
- 179 datasets are in the graph. 35 were researched in depth; the rest appear because a researched dataset uses them or feeds them. Only some have scores: 25 have at least one scored R* assessment and 17 at least one scored UReDI assessment.
- People are pseudonymized. A person appears as a role label and a short code, for example "Team member at NOAA NWS (person C847)". Scorers appear as "Scorer XXXX". Do not try to work out who they are. Free text kept from the sources can still name people.

## R* (vulnerability)
- R* = 0.40·D + 0.30·P + 0.20·(100 − RRS) + 0.10·DIRS, from 0 to 100. A higher R* means a more vulnerable dataset.
- D = data risk, P = people risk, DIRS = dependent infrastructure resilience (for these three a higher value is worse). RRS = repository resilience (a higher value is better, which is why the formula uses 100 − RRS).
- Triage tiers: Mirror now (70 and above), Stabilize and mirror (40 to 69), Monitor (below 40).
- A dataset can have several R* assessments, from different scorers and from two forms (the "R* Scoring Calculator" and the "R* scoring page"). They can disagree widely. Always report every value, or the lowest and highest, and say how many there are. Where one number is needed the page uses the median of the scored assessments, and the tier is the tier of that median. That is a display rule, not a consensus the scorers reached.
- The two forms treat unanswered conditions differently (the scoring page leaves the score empty, the calculator counts them as zero), so scores from different forms are not strictly comparable.
- "Not scored" assessments are forms that were saved without a composite score. They never count.
- "Web-research suggestion" entries are pre-filled suggestions from web research, not a scorer's judgment. They are listed but never counted in any score here.

## UReDI (priority)
- Urgency, Recoverability Difficulty and Importance: 15 components scored 1 to 5, combined into a priority score from 0 to 100. Higher means higher priority. Tiers: Critical Priority 65–100, High 40–64, Moderate 20–39, Low 0–19.
- As with R*, a dataset can have several, and all are listed.

## Scorer experience
- Each scorer said how well they know the dataset they scored: expert, heavy user, light user, or never used. A few assessments list two levels and are counted in both groups; a few have none recorded.
- scores.md gives the experience for every assessment, so you can compare, for example, experts' scores with those of light users.

## Dependencies
- Every dependency is written "X depends on Y". If Y fails or leaves, X is affected.
- The strength (high, medium or low) was NOT judged by a person. It is derived from the kind of relationship: a direct input, processing method, quality control, observing system, instrument, contributing network, producer, maintainer, funder, team member or derived product is high; other kinds are medium; a link the source marks as weak drops one level. Nothing is rated critical. Say this whenever you use the strength.
- Only high dependencies are followed when counting what is downstream. Medium and low ones are listed but not followed.
- "Datasets downstream" of a record: the datasets that depend on it directly or through a chain of high dependencies. It says what is recorded as depending on what. It does not say a failure is likely.
- Many dataset-to-dataset dependencies are recorded as a chain of processing steps (dataset → step → step → dataset). The page's "Cascading impact" view leaves out paths that go through a processing step, so it can show fewer datasets than the downstream count. criticality.md gives both numbers.
- A missing dependency means nothing was recorded, not that there is none.

## Limits
- Coverage is uneven: the 35 researched datasets have far more detail than the others.
- Scores are the opinions of individual scorers at a workshop, some of whom had never used the dataset. They are not an official rating by the agencies that run the datasets.
- Some records may be duplicates under different names (especially people named only in a dataset's metadata, and instrument groups such as "Rain gauges").
- For detail beyond these files (evidence, every checklist answer), use the JSON-LD graph and its evidence file; reuse.md explains how.
