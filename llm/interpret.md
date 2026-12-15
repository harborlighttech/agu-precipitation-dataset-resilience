# How to interpret this knowledge graph

## What it is
A graph of what it takes to keep a set of climate datasets alive. Records are datasets, people,
organizations, systems, instruments, platforms and funding sources. A link exists when one record
refers to another in any field, or when a dependency joins them. The page and these files are both
built from the linked-data file `data/kg.jsonld`.

## R* score (datasets only)
R* = 0.40·D + 0.30·P + 0.20·(100 − RRS) + 0.10·DIRS, on a 0–100 scale. Higher = more vulnerable.
- D, data vulnerability (higher is worse): irreplaceable record, critical downstream uses, sole source, long continuous record, essential climate variable.
- P, people vulnerability (higher is worse): no succession plan, key staff retirement-eligible, undocumented knowledge, single person as point of failure.
- RRS, repository resilience (higher is BETTER; it lowers R*): geographic redundancy, verified backups, tested disaster recovery, stable funding, format migration.
- DIRS, data integrity risk (higher is worse): at-risk format, no archival plan, poor documentation, no persistent identifier, signs of bit rot.
Each component is a checklist; a factor marked present earns its points. R* is for ranking datasets assessed the same way. It is not a probability of loss.
The risk level label (critical/high/medium/low) is entered by the assessor, not computed.

## Dependencies and direction
A dependency record reads "source relationship target". With `Requires` the source depends on the target.
With Funds, Produces, Calibrates, Validates, Provides, Supports or Feeds, the target depends on the source.
In `dependencies.md` every record is already rewritten as "X depends on Y".
A dependency comes from a row of the `dependencies` tab, from a list inside a record (a dataset's required
people, systems, funding and input datasets; a system's upstream and downstream systems), or both. Where
both describe the same pair there is one dependency, and the row's relationship and criticality are used.
Criticality words are read as: critical; high or important; medium; low, helpful or supplementary.

## Criticality
- Datasets downstream: how many datasets would be affected if a record failed, following dependency records of high or critical criticality through any number of steps.
- Direct dependents: records that depend on it in one step.
- Chance of failure: a rough 0–1 figure from fields already recorded. Datasets: R*/100. People: separation risk high 0.7 / medium 0.4 / low 0.15, plus 0.2 when no successor is identified. Funding: at risk 0.8 / uncertain 0.5 / stable 0.15. Systems and organizations: risk level critical 0.9 / high 0.7 / medium 0.4 / low 0.15. These scales are a convention of this tool.
- Risk-weighted: datasets downstream × chance of failure. High means much rests on the record and it is fragile.

## Communities
Groups of records more connected to each other than to the rest, found with the Louvain method. Read a
community as records that share a fate. A community shows what is connected, not what is at risk: a
healthy dataset can share a community with a vulnerable one. When that happens, check whether they rely
on the same people, systems or funding.

## Limits
- Only recorded facts are present. Zero downstream datasets, or no links, means nothing has been entered, not that nothing depends on the record.
- Criticality uses dependencies only, not other links between records.
- Community membership can change with small edits to the data.
- Scores are a snapshot as of the metadata `lastUpdated` date.
