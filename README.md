# Precipitation dataset risk knowledge graph

A knowledge graph of precipitation datasets and what they depend on (other datasets, people,
organizations, archives, instruments, platforms, processing steps, observing systems and networks), with
every R* vulnerability and UReDI priority assessment given to a dataset. The graph is published as linked
data and drawn in the browser as an interactive node map, so a dataset's scores can be read next to the
scores of the datasets it is built from, and the reach of a failure can be traced.

Site: https://harborlighttech.github.io/agu-precipitation-dataset-resilience/

All the metadata used for the workshop knowledge graph came from research done by Lynne Merchant.

## Technologies

| Layer | Technology | How it is used here |
|---|---|---|
| Graph model | **RDF**, serialized as **JSON-LD** | Each graph is one JSON-LD file (`data/precip.jsonld`, `data/kg.jsonld`). Records are nodes with an `@id`; a relationship is a property that points at another node's `@id`. The web page reads these files directly |
| Shared vocabulary | **schema.org** (the default `@vocab`), following **Science-on-Schema.org 1.3.0** for dataset fields; **W3C PROV** for derivation | `schema:Dataset`, `Person`, `Organization`; an assessment is a `schema:Review` whose scores are `schema:Rating` nodes; `prov:wasDerivedFrom` and `prov:wasRevisionOf` between datasets |
| Project vocabulary (ontology) | **RDFS** classes and properties with an **OWL** ontology header, published as **Turtle** and JSON-LD | Prefix `pdr`, namespace `urn:org:agu:precip-dataset-risk:vocab:`: 28 classes and 585 properties for what schema.org lacks (dependencies, R* and UReDI frameworks, instruments, processing steps and so on). In `ontology/`, with a JSON-LD context and a class diagram |
| Identifiers | DOIs and RORs where they exist; otherwise URNs with a name-based **UUID** (version 5) | Ids do not change between builds. People and scorers in the workshop graph get a keyed UUID (HMAC-SHA256), so they are pseudonymous but stable |
| Building the graphs | **Python 3**, standard library only for the converters | `tools/export_to_jsonld.py` (workshop export and scores to JSON-LD), `tools/json_to_jsonld.py` (synthetic JSON to JSON-LD), `tools/ontology/build_ontology.py` (vocabulary). Optional: `openpyxl` to read the synthetic data's workbook and `networkx` for one summary file. The output loads in any RDF library; `llm/reuse.md` has worked `rdflib` and SPARQL examples |
| Editing the synthetic data | An **Excel workbook** (.xlsx) | `data/kg-workbook.xlsx`, one tab per record type; `tools/sheet_to_json.py` converts it |
| Visualization | **D3 v7** drawing **SVG** | `d3-force` lays out the node map, `d3-zoom` and `d3-drag` handle interaction, `d3.polygonHull` draws the group outlines, and `d3.tree` lays out the ontology's class diagram |
| Community detection | **graphology** with its **Louvain** implementation | Finds groups of closely linked records in the browser, with a fixed random seed so the groups are repeatable |
| The app | One static **HTML** file with plain JavaScript and CSS; no build step, no server, no framework | `index.html`; D3, graphology and the fonts are vendored in `lib/`. Hosted on **GitHub Pages** |
| For AI assistants | The **llms.txt** convention with Markdown summaries, and a sitemap | `llms.txt`, `llms-full.txt`, `llm/`, generated from the same JSON-LD so they agree with the page |
| Type and icons | Montserrat and Lora (SIL Open Font License); Font Awesome Free icons (CC BY 4.0) | Fonts in `lib/fonts/`; icon paths embedded in `index.html` |

### How the pieces fit together

```
workshop dataset export + score files ──tools/export_to_jsonld.py──►  data/precip.jsonld  (+ data/precip-evidence.jsonld)
data/kg-workbook.xlsx ──tools/sheet_to_json.py──► data/kg.json ──tools/json_to_jsonld.py──►  data/kg.jsonld
tools/ontology/terms.txt ──tools/ontology/build_ontology.py──►  ontology/  (Turtle, JSON-LD, context, term list, diagram)

data/*.jsonld ──► index.html           D3 node map, Louvain groups, side panel, guide and tour
data/*.jsonld ──► tools/build_llm_files.py ──► llms.txt, llm/   text for AI assistants
```

## The data folder

`data/` holds two separate graphs. **Do not mix them.**

| File | Real or synthetic | What it is |
|---|---|---|
| `data/precip.jsonld` | **Real workshop data** | The workshop graph: real precipitation datasets, what they depend on, and every R* and UReDI assessment. **The page opens on this file.** About 4.6 MB |
| `data/precip-evidence.jsonld` | **Real workshop data** | The evidence behind the workshop graph: evidence items, gap items, research runs with their source citations, and data-flow text. Linked from the graph, not drawn on the map. About 5.4 MB |
| `data/kg.jsonld` | Synthetic | The synthetic test graph as JSON-LD. Every organization, dataset, person, score and relationship in it was invented to test the tools. On the page: "Graph: Synthetic test data" |
| `data/kg.json` | Synthetic | The same synthetic data as plain JSON (template schema 4.0.0), the earlier format, written from the workbook. Kept for people who used it; the page does not read it |
| `data/kg-workbook.xlsx` | Synthetic | The same synthetic data as a workbook, one tab per record type |

What each graph contains:

| | Workshop graph (`precip.jsonld`) | Synthetic graph (`kg.jsonld`) |
|---|---|---|
| Records on the map | 963: 179 datasets, 343 people, 90 organizations, 14 archives, 161 instruments, 18 platforms, 114 processing steps, 23 observing systems, 14 observing networks, 7 reference sources | 68: datasets, people, organizations, systems, instruments, platforms, funding sources |
| Dependencies | 677 (strength derived from the kind of relationship) | 103 (strength entered by hand) |
| Assessments | 159: R* and UReDI forms from 23 scorers, plus web-research suggestions. 25 datasets have a scored R* | 14 R* assessments, one each for 14 of the 15 datasets |
| People | Pseudonymized: a role label and a keyed id, no names on the nodes | Invented |
| Source | The workshop's dataset export (v1.1) and score files, 16 December 2026 | `tools/generate_synthetic.py` |

The page shows a banner whenever the synthetic graph is loaded, and the credit line whenever the workshop
graph is loaded.

## Where things are on the website

| What | Address (under the site address above) | On the page |
|---|---|---|
| The workshop graph as JSON-LD, and its evidence file | `data/precip.jsonld`, `data/precip-evidence.jsonld` | "Get the data" button; "Graph: Workshop data" on the page |
| Crosswalk: each field of the workshop's export and score files and where it is in the workshop graph | `crosswalk/workshop.html` (searchable page), `crosswalk/workshop.csv` | "Get the data" button |
| The synthetic test graph as JSON-LD | `data/kg.jsonld` | "Get the data" button; "Graph: Synthetic test data" on the page |
| The earlier plain JSON (schema 4.0.0) | `data/kg.json` | "Get the data" button |
| Crosswalk: each field of the earlier JSON and where it is in the synthetic graph's JSON-LD | `crosswalk/` (searchable page), `crosswalk/crosswalk.csv` | "Get the data" button; also linked from "All filled fields" on any record |
| The vocabulary (ontology): readable term list | `ontology/` | "Get the data" button |
| The vocabulary as RDF | `ontology/precip-dataset-risk.ttl`, `ontology/precip-dataset-risk.jsonld` | "Get the data" button |
| The JSON-LD context on its own | `ontology/context.jsonld` | "Get the data" button |
| Conceptual model: a diagram of the classes, their superclasses and subclasses, and the properties that connect them | `ontology/diagram.html` | "Get the data" button |
| Guide to reusing the graph, readable by AI assistants | `llm/reuse.md` | "Get the data" and "Ask AI" |
| Index for AI assistants | `llms.txt` | "Ask AI" button |
| Guided tour of the page | built into `index.html` | "Read the guide", then "Take the tour" |

## The workshop data

`data/precip.jsonld` is built from the NYCE precipitation workshop's dataset export and scores. All the
metadata came from research done by Lynne Merchant; the page shows that credit at the bottom whenever
this graph is loaded. `docs/decisions/` records every choice behind it. In short:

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


## The synthetic test data

`data/kg.jsonld`, `data/kg.json` and `data/kg-workbook.xlsx` are synthetic: every organization, dataset,
person, score and relationship was invented to test the viewer and the pipeline. They are kept on purpose,
as a small graph (68 records) that is safe to experiment with. Choose "Graph: Synthetic test data" on the
page to see it.

The synthetic data still uses the older R* checklist. It is to be regenerated on the real framework
(R* 2.0, 19 conditions).

### Update the synthetic data from the workbook

The workshop graph is not built this way; it comes straight from the workshop's export and score files
(see "The workshop data"). This section is only for the synthetic test data.

Edit `data/kg-workbook.xlsx`, then:

```
pip install openpyxl
python tools/sheet_to_json.py --xlsx data/kg-workbook.xlsx --out data/kg.json
git commit -am "Update synthetic graph" && git push
```

That rewrites `data/kg.json`, `data/kg.jsonld` and the text files for AI assistants in one go.

#### Workbook layout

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

### If you used the earlier JSON

`data/kg.json` is still written and published, but the page and the assistant files now read
`data/kg.jsonld`. What changed:

- **Field names.** Groupings such as `basicInformation` and `riskAssessment` are gone; each field is a
  property on the record or on a nested node. The crosswalk lists all 815 fields: 537 go to the project
  vocabulary, 255 to schema.org, 1 to PROV, and 22 are left out with a note saying where the same
  information is.
- **Ids.** Records point at each other by `@id` (a DOI or ROR, otherwise
  `urn:org:agu:precip-dataset-risk:{concept}:{uuid}`). The short record id (`ds-...`, `p-...`) is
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

## Using the page

The next four sections describe what the page does with a graph.

### How links are found

The app reads a JSON-LD graph (`data/precip.jsonld` unless another is chosen). It links two records when any property of one points at the
other, directly or through a nested node (a Role, a Review and so on), and it adds every
`pdr:Dependency` as a link between its source and target. Louvain runs on that undirected
graph (a pair with several relationships gets a higher weight).

"Communities from" in the page chooses what Louvain runs on:

- **All links**: every link, as above.
- **Dependencies only**: just the dependencies, weighted by criticality
  (critical 4; high or important 3; medium 2; low, helpful or supplementary 1; unstated 2). Other links are still drawn, faint and
  dashed, and still show when you click a node. Records that no dependency mentions are
  gray and belong to no community.

### Most critical datasets and the cascade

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

### Guide and tour

"Read the guide" explains what each control does and how to interpret the results: scores (the spread
between scorers, tiers, scorer experience), dependencies (the chain of scores, downstream counts, the
cascade) and groups (tier bands, Louvain communities), with common questions and limits.

"Take the tour", at the top of the guide, walks through the page in 16 steps: a spotlight on one part of
the screen with a short explanation. It uses whichever graph is loaded, selects a scored dataset to show
the side panel and a cascade, switches to the Louvain grouping for one step, and puts the visitor's
grouping, click mode and selection back when it ends. Next and
Back, the arrow keys, and Esc to stop. The steps are the `steps` list in the tour section of `index.html`.

### Look and feel

Fonts and colors follow https://data.agu.org/impactful-datasets/ : Montserrat for headings and
labels, Lora for running text, and that site's ink, rule and category colors. They are set as
CSS variables at the top of `index.html`. The font files in `lib/fonts/` are under the SIL Open
Font License (license texts alongside).

## Linked data (JSON-LD) and the project vocabulary

Both graphs are RDF written as JSON-LD and use the same conventions. (`data/kg.jsonld` holds the same
records as the earlier `data/kg.json`; `data/precip.jsonld` is built straight from the workshop files.)
schema.org is the default vocabulary. Where schema.org has no good match, the file uses the project's own classes and
properties, defined in `ontology/precip-dataset-risk.ttl` under the namespace
`urn:org:agu:precip-dataset-risk:vocab:` (prefix `pdr`). The namespace is a URN, so a term cannot
be opened in a browser; `ontology/index.html` lists every term with its definition.

- Record ids: a DOI or ROR is the node's `@id` where one exists; otherwise
  `urn:org:agu:precip-dataset-risk:{concept}:{uuid}`. The uuid is derived from the record's
  own id in its source (the workbook's `id` column, or the workshop export's entity id), so it does not change
  between runs. Every record also carries that id, and any DOI or ROR, as `schema:identifier` →
  `schema:PropertyValue` (the one named "Record id" is the short id the page shows).
- Dataset fields follow Science-on-Schema.org 1.3.0 where it has a recommendation
  (identifier, license, distribution, temporal and spatial coverage, `prov:wasDerivedFrom`).
- An R* assessment is a `schema:Review` (one per dataset in the synthetic graph; one per scorer form in
  the workshop graph, which has UReDI reviews as well): `reviewRating` holds the composite score,
  `pdr:componentRating` the four variables, and `pdr:factorRating` each checklist condition.
  `bestRating` and `worstRating` say which end is good: 0 is best for R*, D, P and DIRS; 100 is
  best for RRS.
- In the synthetic graph, nested dependency lists (a dataset's required people, systems, funding and input datasets; a
  system's upstream and downstream systems) become `pdr:Dependency` nodes. There is one node per
  pair of records: where a row of the `dependencies` tab describes the same pair, the nested entry
  is merged into it, the row's relationship and criticality are kept, and the nested entry only
  fills gaps (its role goes to `pdr:dependencyRole`).
- In the workshop graph a dependency comes from one of the export's links, with a criticality derived
  from the kind of relationship (`pdr:criticalityBasis` marks it as derived).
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
reads only JSON-LD; a plain JSON file is refused with a message. `tools/build_llm_files.py` takes its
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

`llms.txt` has its own section pointing to both graphs (`data/precip.jsonld`, `data/kg.jsonld`), the
vocabulary and the crosswalks, so an assistant knows where the linked data is and how to read it. The question box on the
page offers "How can I reuse this knowledge graph's JSON-LD in my own tools?" among its ready
questions, and the "Get the data" dialog has a button that opens it.

The synthetic files are generated from `data/kg.json` (field text) and its JSON-LD form (links and
dependencies); the workshop files from `data/precip.jsonld`. `tools/sheet_to_json.py` rebuilds them every
time it runs; to rebuild them alone, after rebuilding the workshop graph, or after moving the site to
another address:

```
python tools/build_llm_files.py --base-url https://<user>.github.io/<repo>/
```

Commit `llms.txt`, `llms-full.txt`, `sitemap.xml` and the `llm/` folder along with the data files.
The files are split so that each stays small as the data grows: an assistant reads the index,
a table, and only the record files a question needs. Community
detection in these files needs `pip install networkx`; without it that one file says so.

The record-type icons and the wand on the "Ask AI" button and the download arrow on "Get the data" are from Font Awesome Free (https://fontawesome.com), icons licensed
CC BY 4.0; the SVG paths are embedded in `index.html`.

## Files

The files in `data/` are described under "The data folder" above.

| Path | What it is |
|---|---|
| `index.html` | The web app (one file; libraries and fonts are in `lib/`) |
| `tools/sheet_to_json.py` | Converts the synthetic data's workbook (`data/kg-workbook.xlsx`) to JSON and JSON-LD |
| `tools/export_to_jsonld.py` | Builds `data/precip.jsonld` and `data/precip-evidence.jsonld` from the workshop's dataset export and scores (needs the secret key; see "The workshop data") |
| `crosswalk/` | Two crosswalks: the earlier JSON to the synthetic graph (`index.html`, `crosswalk.csv`), and the workshop export and scores to the workshop graph (`workshop.html`, `workshop.csv`) |
| `tools/ontology/export_map.txt` | The table behind the workshop crosswalk |
| `tools/build_crosswalk.py` | Rewrites `crosswalk/` from the mapping tables |
| `ontology/` | The project vocabulary (`precip-dataset-risk.ttl`, `.jsonld`), the JSON-LD context and a readable term list |
| `tools/json_to_jsonld.py` | Converts `data/kg.json` to `data/kg.jsonld` |
| `tools/ontology/` | `terms.txt` (every own class and property, with its definition and the fields it covers), `schema_map.txt` (fields kept as schema.org), and `build_ontology.py` |
| `docs/decisions/` | The decisions behind loading the real workshop data: privacy and identifiers, new classes, and every field (`real-data-decisions.md`, `real-data-decisions-2-fields.md`), and what was built from them (`real-data-build-notes.md`) |
| `tools/template.json` | The JSON template (schema 4.0.0) the converter follows |
| `tools/generate_synthetic.py` | Regenerates the synthetic data |
| `tools/build_llm_files.py`, `tools/build_llm_workshop.py` | Write the text files for AI assistants (`llms.txt`, `llm/`) for both graphs |
| `tools/ontology/build_diagram.py` | Writes `ontology/diagram.html`, the class diagram of the vocabulary |
| `lib/` | D3, graphology and the fonts, vendored so the site needs no CDN |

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
