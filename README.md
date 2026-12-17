# Climate data knowledge graph viewer

A static site that draws a knowledge graph of climate datasets, and the people, organizations,
systems, instruments, platforms and funding they depend on, as a node graph. The graph is published
as linked data (`data/kg.jsonld`: schema.org plus a small project vocabulary), which is the file the
page reads. Communities are found with the Louvain method and used to group and color the nodes.
Click a node to see what it is and to highlight its links.

Site: https://harborlighttech.github.io/agu-precipitation-dataset-resilience/

**The data in `data/` is synthetic.** Every organization, dataset, person, score and
relationship was invented to test the viewer.

## Where things are on the website

| What | Address (under the site address above) | On the page |
|---|---|---|
| The synthetic test graph as JSON-LD | `data/kg.jsonld` | "Get the data" button; "Graph: Synthetic test data" on the page |
| The vocabulary (ontology): readable term list | `ontology/` | "Get the data" button |
| The vocabulary as RDF | `ontology/precip-dataset-risk.ttl`, `ontology/precip-dataset-risk.jsonld` | "Get the data" button |
| The JSON-LD context on its own | `ontology/context.jsonld` | "Get the data" button |
| The workshop graph as JSON-LD, and its evidence file | `data/precip.jsonld`, `data/precip-evidence.jsonld` | "Get the data" button; "Graph: Workshop data" on the page |
| Crosswalk: each field of the workshop's export and score files and where it is in the workshop graph | `crosswalk/workshop.html` (searchable page), `crosswalk/workshop.csv` | "Get the data" button |
| Crosswalk: each field of the earlier JSON and where it is in the synthetic graph's JSON-LD | `crosswalk/` (searchable page), `crosswalk/crosswalk.csv` | "Get the data" button; also linked from "All filled fields" on any record |
| Guide to reusing the graph, readable by AI assistants | `llm/reuse.md` | "Get the data" and "Ask AI" |
| Index for AI assistants | `llms.txt` | "Ask AI" button |
| Conceptual model: a diagram of the classes, their superclasses and subclasses, and the properties that connect them | `ontology/diagram.html` | "Get the data" button |
| Guided tour of the page | built into `index.html` | "Read the guide", then "Take the tour" |
| The earlier plain JSON (schema 4.0.0) | `data/kg.json` | "Get the data" button |

### If you used the earlier JSON

`data/kg.json` is still written and published, but the page and the assistant files now read
`data/kg.jsonld`. What changed:

- **Field names.** Groupings such as `basicInformation` and `riskAssessment` are gone; each field is a
  property on the record or on a nested node. The crosswalk lists all 815 fields: 537 go to the project
  vocabulary, 255 to schema.org, 1 to PROV, and 22 are left out with a note saying where the same
  information is.
- **Ids.** Records point at each other by `@id` (a DOI or ROR, otherwise
  `urn:org:agu:precip-dataset-risk:{concept}:{uuid}`). The short spreadsheet id (`ds-...`, `p-...`) is
  kept on every record as an identifier named "Record id".
- **Dependencies.** Rows of the `dependencies` tab and the lists nested inside records (a dataset's
  required people, systems, funding and input datasets; a system's upstream and downstream systems) are
  merged into one `pdr:Dependency` per pair of records. With the synthetic data that is 103: the 76 rows,
  with 74 nested entries merged into them and 27 nested entries that had no row. Where both describe a
  pair, the row's relationship and criticality are kept.
- **R\*.** The score, its four variables and each checklist condition are `schema:Review` and
  `schema:Rating` nodes.
- **Not carried over.** A dataset's own platform list (read the platform from the Instrument record), so
  the map no longer draws a direct dataset-to-platform link; people's persistent identifiers.
- **`pidProvider`** is kept, as `pdr:pidProvider` on the DOI's identifier node.

## The workshop data

All the metadata used for this knowledge graph came from research done by Lynne Merchant. The page shows
this credit at the bottom whenever the workshop data is loaded.

The page opens on `data/precip.jsonld`, built from the NYCE precipitation workshop's dataset export and
scores. `docs/decisions/` records every choice behind it. In short:

- 35 datasets and the 641 entities of the export's joined network, plus people, instruments and platforms
  named only in a dataset's metadata.
- People are pseudonymized: a person node has a role label and a keyed id, not a name. Scorers appear as
  "Scorer XXXX" with their experience level; names, emails and ORCIDs in the score files are never read
  into the output. Free text (notes, evidence, a person's title and status) is kept as the sources have
  it and can name people, so the graph is pseudonymized, not anonymous.
- Every assessment is its own `schema:Review`: the web-research suggestion and each scorer's R* and
  UReDI forms. The page combines scorers' R* scores as the viewer chooses ("R* shown as").
- Dependencies come from the export's links. Related, companion, predecessor, earlier version, former
  team member, mirror and contributor are plain links; every other relation type is a dependency, with a
  criticality derived from the relation type and link strength (marked as derived, not assessed).
- Evidence items, gap items and research runs are in `data/precip-evidence.jsonld`.

To rebuild from a new export:

```
PDR_ID_KEY='<the secret key>' python tools/export_to_jsonld.py \
    --export <path to dataset-export folder> --scores <path to all-scores folder>
python tools/build_llm_files.py        # refreshes the text files for AI assistants, for both graphs
```

Ids are stable from one export to the next. Things other than people get a DOI or a UUID derived from the
export's own entity id. People and scorers get a keyed UUID, so the same key must be used every time. The
key is not in this repository and must never be committed; without it, person and scorer ids would change.

`crosswalk/workshop.html` lists each field of the export and score files with the property that holds it,
the node it is on and what changed. It is generated from `tools/ontology/export_map.txt`, a hand-kept table
that documents what `tools/export_to_jsonld.py` does: change the two together, then run
`python tools/build_crosswalk.py`.

On the page, "Graph" switches between the workshop data and the synthetic test data.

- A dataset's panel always lists every R* and UReDI assessment, with the lowest and highest value.
- "R* shown as" sets what lists show: every scorer's value side by side ("All values", the default), or
  the median, mean, highest or lowest. Where the map needs one number (size, color, ranking) it uses that
  choice, and the median under "All values". "Scorer experience" counts only scorers who
  rated their own experience with the dataset as expert, heavy user, light user or never used; the panel
  shows the scores of all four groups in a "By scorer experience" table. Web-research
  suggestions are listed but never counted.
- "Scores along the dependency chain" in a dataset's panel puts its R* and UReDI values beside those of
  the datasets it is built from and the datasets built from it (following inputs through processing steps).
- "Group by: R* risk tier" (how the workshop data opens) arranges the map in bands by tier: Mirror now,
  Stabilize and mirror, Monitor. Each scored dataset sits in its band with the records that belong only
  to it; records serving datasets in more than one tier are in "Shared across tiers"; unscored datasets
  and their records are in "Not scored". "Group by: Louvain community" returns to link-based groups.
- The map opens colored by entity type. "Color by: R* score" or "UReDI priority" shades datasets from light (low) to dark (high).
- Archives (organizations that hold data) are their own entity type.
- A record's links are grouped by kind of relationship: direct inputs together, "built from it" together.
- Downstream counts, the ranking and the cascade follow the main dependencies only: those rated high or
  critical. Medium and low ones are listed in a record's links but not followed. In the workshop data
  the rating is derived from the kind of relationship, not judged by a person. (An earlier "Dependencies
  traced" control for this was removed.)
- Hovering over a dataset shows all its R* and UReDI scores.

Not yet done for the workshop data:

- The synthetic data still uses the older R* checklist. It is to be regenerated on the real framework
  (R* 2.0, 19 conditions), with the Google Sheet's R* columns.

## Files

| Path | What it is |
|---|---|
| `index.html` | The web app (one file; libraries and fonts are in `lib/`) |
| `data/kg.json` | The knowledge graph as plain JSON (schema 4.0.0), written from the spreadsheet |
| `data/kg-workbook.xlsx` | The same data as a workbook, one tab per content type |
| `tools/sheet_to_json.py` | Converts the Google Spreadsheet (or an .xlsx export) to JSON |
| `data/precip.jsonld` | The workshop graph: the real precipitation datasets, what they depend on and every R* and UReDI assessment. The app opens on this |
| `data/precip-evidence.jsonld` | Evidence items, gap items, research runs and data-flow text behind the workshop graph |
| `tools/export_to_jsonld.py` | Builds the two files above from the workshop's dataset export and scores (needs the secret key; see below) |
| `data/kg.jsonld` | The synthetic test graph as JSON-LD (schema.org plus the project vocabulary); pick "Synthetic test data" under "Graph" |
| `crosswalk/` | Two crosswalks: the earlier JSON to the synthetic graph (`index.html`, `crosswalk.csv`), and the workshop export and scores to the workshop graph (`workshop.html`, `workshop.csv`) |
| `tools/ontology/export_map.txt` | The table behind the workshop crosswalk |
| `tools/build_crosswalk.py` | Rewrites `crosswalk/` from the mapping tables |
| `ontology/` | The project vocabulary (`precip-dataset-risk.ttl`, `.jsonld`), the JSON-LD context and a readable term list |
| `tools/json_to_jsonld.py` | Converts `data/kg.json` to `data/kg.jsonld` |
| `tools/ontology/` | `terms.txt` (every own class and property, with its definition and the fields it covers), `schema_map.txt` (fields kept as schema.org), and `build_ontology.py` |
| `docs/decisions/` | The decisions behind loading the real workshop data: privacy and identifiers, new classes, and every field (`real-data-decisions.md`, `real-data-decisions-2-fields.md`), and what was built from them (`real-data-build-notes.md`) |
| `tools/template.json` | The JSON template (schema 4.0.0) the converter follows |
| `tools/generate_synthetic.py` | Regenerates the synthetic data |

## Host on GitHub Pages

1. Create a repository and commit everything in this folder to it.
2. In the repository: Settings > Pages > "Deploy from a branch", branch `main`, folder `/ (root)`.
3. Open `https://<user>.github.io/<repo>/`.

## Point the app at a JSON-LD file

- Default: edit `DEFAULT_DATA_URL` near the top of the script in `index.html`.
- Per link: add `?data=<url>` to the page address, e.g.
  `https://<user>.github.io/<repo>/?data=https://raw.githubusercontent.com/<user>/<repo>/main/data/kg.jsonld`
- In the page: paste a URL in the "Data URL" box and press Load.

The host of the JSON must allow cross-origin requests. GitHub Pages and
`raw.githubusercontent.com` do.

## Update the data from the Google Spreadsheet

```
pip install openpyxl
python tools/sheet_to_json.py --sheet <spreadsheet id or URL> --out data/kg.json
git commit -am "Update knowledge graph" && git push
```

`--sheet` downloads the spreadsheet as .xlsx, which works only while the sheet is shared
as "Anyone with the link can view". Otherwise use File > Download > Microsoft Excel and
run `python tools/sheet_to_json.py --xlsx <file> --out data/kg.json`.

### Spreadsheet layout

- One tab per content type: `datasets`, `people`, `organizations`, `systems`,
  `instruments`, `platforms`, `fundingSources`, `dependencies`
  (`documentation` and `events` tabs are converted too if you add them).
- Row 1: field paths from the template (do not rename). Row 2: entry hints (ignored).
  Data starts on row 3. A row with an empty `id` is skipped.
- A header ending in `[]` holds several values in one cell, separated by `;`.
- A list of records is one record per line in the cell: `key: value | key: value`.
- Links between records are made by typing another record's `id`.
- R* scores are computed, not typed: fill each factor's `present` (Yes/No) and `notes`;
  the converter adds the factor text and points and computes component and composite scores.

## How links are found

The app reads `data/kg.jsonld`. It links two records when any property of one points at the
other, directly or through a nested node (a Role, a Review and so on), and it adds every
`pdr:Dependency` as a link between its source and target. Louvain runs on that undirected
graph (a pair with several relationships gets a higher weight).

"Communities from" in the page chooses what Louvain runs on:

- **All links**: every link, as above.
- **Dependencies only**: just the dependencies, weighted by criticality
  (critical 4; high or important 3; medium 2; low, helpful or supplementary 1; unstated 2). Other links are still drawn, faint and
  dashed, and still show when you click a node. Records that no dependency mentions are
  gray and belong to no community.

## Most critical datasets

The side panel's "Most critical datasets" table lists only datasets that other datasets depend on (12 at
first, with a "Show all" link). It opens ranked by **risk-weighted** (first number column), highest
first; click any heading to sort by it and click again to reverse the order. Datasets with no value for
the sorted column always come last. The columns are risk-weighted, R* score and datasets downstream. **Datasets downstream** is how
many datasets would be affected, directly or through a chain, if that node failed. It is traced through the merged
dependencies only, and only those rated high or critical.

Direction: a dependency record reads "source *relationship* target". The source depends on
the target (`Requires`), except when the relationship starts with funds, produces,
calibrates, validates, provides, supports or feeds; then the target depends on the source.

**Risk-weighted** multiplies datasets downstream by a rough chance of failure read from the
record. The scales are a starting point, set in `likelihood()` in `index.html`:

| Type | Field | Scale |
|---|---|---|
| Dataset | R* composite score | score / 100 |
| Person | `pdr:separationRiskLevel`, `pdr:successorIdentified` | high 0.7, medium 0.4, low 0.15; plus 0.2 with no successor identified |
| Funding source | `pdr:fundingStability` | at risk 0.8, uncertain 0.5, stable 0.15 |
| System | `pdr:systemRiskLevel` | critical 0.9, high 0.7, medium 0.4, low 0.15 |
| Organization | `pdr:organizationalRiskLevel` | as for systems |

"Size by: Downstream datasets" sizes the nodes by the same count.

Lines do not respond to hovering or clicking; a record's panel lists its links grouped by kind of
relationship.

The "On click, show" toggle (Direct links, the default, or Cascading impact) switches what a click highlights from a node's direct links to
its dependencies in both directions, drawn as arrows that point from a record to what depends on it.
Red arrows lead to everything downstream: each affected record is marked with the number of steps from
the clicked node, and the panel lists them step by step. Blue arrows lead in from the datasets the
clicked node depends on directly (one step only; other kinds of record it depends on are in its links). Only downstream paths that end at a dataset are shown: a record that is not a
dataset stays only when a dataset further along depends on it. Paths through a processing step are left
out of the cascade (the "datasets downstream" count still includes them). It uses the same tracing as the ranking.

## Guide and tour

"Read the guide" explains what each control does and how to interpret the results: scores (the spread
between scorers, tiers, scorer experience), dependencies (the chain of scores, downstream counts, the
cascade) and groups (tier bands, Louvain communities), with common questions and limits.

"Take the tour", at the top of the guide, walks through the page in 16 steps: a spotlight on one part of
the screen with a short explanation. It uses whichever graph is loaded, selects a scored dataset to show
the side panel and a cascade, switches to the Louvain grouping for one step, and puts the visitor's
grouping, click mode and selection back when it ends. Next and
Back, the arrow keys, and Esc to stop. The steps are the `steps` list in the tour section of `index.html`.

## Look and feel

Fonts and colors follow https://data.agu.org/impactful-datasets/ : Montserrat for headings and
labels, Lora for running text, and that site's ink, rule and category colors. They are set as
CSS variables at the top of `index.html`. The font files in `lib/fonts/` are under the SIL Open
Font License (license texts alongside).

## Linked data (JSON-LD) and the project vocabulary

`data/kg.jsonld` holds the same records as `data/kg.json`, as RDF. schema.org is the default
vocabulary. Where schema.org has no good match, the file uses the project's own classes and
properties, defined in `ontology/precip-dataset-risk.ttl` under the namespace
`urn:org:agu:precip-dataset-risk:vocab:` (prefix `pdr`). The namespace is a URN, so a term cannot
be opened in a browser; `ontology/index.html` lists every term with its definition.

- Record ids: a DOI or ROR is the node's `@id` where one exists; otherwise
  `urn:org:agu:precip-dataset-risk:{concept}:{uuid}`. The uuid is derived from the record's
  spreadsheet id, so it does not change between runs. Every record also carries its spreadsheet
  id, and any DOI or ROR, as `schema:identifier` → `schema:PropertyValue`.
- Dataset fields follow Science-on-Schema.org 1.3.0 where it has a recommendation
  (identifier, license, distribution, temporal and spatial coverage, `prov:wasDerivedFrom`).
- The R* assessment is a `schema:Review` per dataset: `reviewRating` holds the composite score,
  `pdr:componentRating` the four variables, and `pdr:factorRating` each checklist condition.
  `bestRating` and `worstRating` say which end is good: 0 is best for R*, D, P and DIRS; 100 is
  best for RRS.
- Nested dependency lists (a dataset's required people, systems, funding and input datasets; a
  system's upstream and downstream systems) become `pdr:Dependency` nodes. There is one node per
  pair of records: where a row of the `dependencies` tab describes the same pair, the nested entry
  is merged into it, the row's relationship and criticality are kept, and the nested entry only
  fills gaps (its role goes to `pdr:dependencyRole`).
- People's persistent identifiers (ORCID and the like) are left out on purpose.

To change a mapping or a definition, edit `tools/ontology/terms.txt` or `schema_map.txt`, then run:

```
python tools/ontology/build_ontology.py     # rewrites ontology/
python tools/ontology/build_diagram.py      # rewrites ontology/diagram.html, the conceptual model
python tools/json_to_jsonld.py              # rewrites data/kg.jsonld
python tools/build_crosswalk.py             # rewrites crosswalk/
python tools/ontology/mapping.py            # lists template fields that have no mapping
```

`tools/sheet_to_json.py` rewrites `data/kg.jsonld` every time it writes `data/kg.json`. The viewer
reads `data/kg.jsonld`; a plain JSON file is refused with a message. `tools/build_llm_files.py` takes its
links and dependencies from the same JSON-LD, so the page and the assistant files agree.

`crosswalk/index.html` lists all 815 JSON fields with the JSON-LD property that holds each one, the node
it is on, and what changed on the way. Run `python tools/build_crosswalk.py` after changing a mapping.

## Letting an AI assistant answer questions about the data

The page draws itself with JavaScript, so an assistant that fetches it sees no data. The same
information is published as text:

| File | Contents |
|---|---|
| `llms.txt` | Index for assistants: what this is, and which file answers which question |
| `llms-full.txt` | Everything below in one file |
| `llm/overview.md` | Counts, datasets ranked by R*, most critical records |
| `llm/interpret.md` | The R* formula, dependency direction, criticality, communities, limits |
| `llm/reuse.md` | How to reuse the JSON-LD graph: addresses of the graph and vocabulary, how ids, dependencies and R* are written, worked Python and SPARQL examples |
| `llm/datasets.md`, `people.md`, ... | One table per record type: main figures and a link to each record's file |
| `llm/records/<id>.md` | One small file per record: key facts, criticality, every link |
| `sitemap.xml` | The addresses above, for search engines |
| `llm/dependencies.md` | Every dependency as "X depends on Y" |
| `llm/criticality.md` | Downstream reach and risk-weighted rank for every record |
| `llm/communities.md` | Louvain groups and the links that cross between them |
| `llm/graph.json` | Compact nodes and links |

The files above describe the synthetic graph. The workshop graph has its own set, which `llms.txt` lists
first and tells assistants to use unless the question is about the test data:

| File | Contents |
|---|---|
| `llm/workshop/overview.md` | Counts, scored datasets ranked by R* with every scorer's value and the tier, the records most datasets depend on |
| `llm/workshop/interpret.md` | R* and its tiers, UReDI, why a dataset has several scores, scorer experience, how dependency strength was derived, limits |
| `llm/workshop/datasets.md` | One row per dataset with all R* and UReDI values and a link to its file |
| `llm/workshop/scores.md` | Every assessment: scorer pseudonym, experience, score, tier, R* components; summary by experience level |
| `llm/workshop/dependencies.md` | Every dependency as "X depends on Y", by derived strength |
| `llm/workshop/criticality.md` | For each record, the datasets downstream, with and without paths through processing steps |
| `llm/workshop/other-records.md` | The records that are not datasets |
| `llm/workshop/records/<id>.md` | One file per dataset: facts, scores, what it depends on, what depends on it |
| `llm/workshop/graph.json` | Compact nodes with scores, and dependencies |

`tools/build_llm_workshop.py` writes them from `data/precip.jsonld` alone, using the same rules as the page,
and `tools/build_llm_files.py` calls it. Notes attached to a dependency on a person are left out of these
files, so no descriptive text sits beside a pseudonym. `llms-full.txt` holds the workshop summary files
first, then the synthetic ones. The "Ask AI" prompt tells the assistant which of the two graphs the
visitor is looking at.

On the page, "Ask AI" explains all of this to visitors and has a question box
with "Ask Claude", "Ask ChatGPT" and "Copy prompt" buttons. The buttons open
`https://claude.ai/new?q=...` and `https://chatgpt.com/?hints=search&q=...` with a prompt that
holds only the question and the address of `llms.txt`; no data goes in the prompt, so it does
not grow with the data. Some assistants (Claude among them) refuse to open an address that
arrives in a pre-filled prompt. The prompt tells the assistant to say so, and the visitor then
sends the address as their own message ("Copy index address"), after which it is allowed.

To use it by hand, give the assistant the address of `llms.txt` and ask your question, for example:
"Read https://<user>.github.io/<repo>/llms.txt and tell me which datasets are affected if the
gauge QC lead leaves."

`llms.txt` has its own section pointing to the graph (`data/kg.jsonld`), the vocabulary and the
crosswalk, so an assistant knows where the linked data is and how to read it. The question box on the
page offers "How can I reuse this knowledge graph's JSON-LD in my own tools?" among its ready
questions, and the "Get the data" dialog has a button that opens it.

These files are generated from `data/kg.json` (field text) and its JSON-LD form (links and dependencies). `tools/sheet_to_json.py` rebuilds them every
time it runs; to rebuild them alone, or after moving the site to another address:

```
python tools/build_llm_files.py --base-url https://<user>.github.io/<repo>/
```

Commit `llms.txt`, `llms-full.txt`, `sitemap.xml` and the `llm/` folder along with `data/kg.json`.
The files are split so that each stays small as the data grows: an assistant reads the index,
a table, and only the record files a question needs. Community
detection in these files needs `pip install networkx`; without it that one file says so.

The record-type icons and the wand on the "Ask AI" button and the download arrow on "Get the data" are from Font Awesome Free (https://fontawesome.com), icons licensed
CC BY 4.0; the SVG paths are embedded in `index.html`.
