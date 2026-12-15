# Climate data knowledge graph viewer

A static site that draws the knowledge graph in `data/kg.json` as a node graph.
Communities are found with the Louvain method and used to group and color the nodes.
Click a node to see what it is and to highlight its links.

**The data in `data/` is synthetic.** Every organization, dataset, person, score and
relationship was invented to test the viewer.

## Files

| Path | What it is |
|---|---|
| `index.html` | The web app (one file; libraries and fonts are in `lib/`) |
| `data/kg.json` | The knowledge graph as plain JSON (schema 4.0.0), written from the spreadsheet |
| `data/kg-workbook.xlsx` | The same data as a workbook, one tab per content type |
| `tools/sheet_to_json.py` | Converts the Google Spreadsheet (or an .xlsx export) to JSON |
| `data/kg.jsonld` | The same data as JSON-LD (schema.org plus the project vocabulary); the app loads this by default |
| `crosswalk/` | Where each field of the JSON is in the JSON-LD (`index.html`, `crosswalk.csv`) |
| `tools/build_crosswalk.py` | Rewrites `crosswalk/` from the mapping tables |
| `ontology/` | The project vocabulary (`precip-dataset-risk.ttl`, `.jsonld`), the JSON-LD context and a readable term list |
| `tools/json_to_jsonld.py` | Converts `data/kg.json` to `data/kg.jsonld` |
| `tools/ontology/` | `terms.txt` (every own class and property, with its definition and the fields it covers), `schema_map.txt` (fields kept as schema.org), and `build_ontology.py` |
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

The app links two records when any field of one holds the `id` of the other, and it
adds every record in `dependencies` as a link between its source and target. Louvain
runs on that undirected graph (a pair with several relationships gets a higher weight).

"Communities from" in the page chooses what Louvain runs on:

- **All links**: every link, as above.
- **Dependencies only**: just the records in `dependencies`, weighted by criticality
  (critical 4, high 3, medium 2, low 1; unstated 2). Other links are still drawn, faint and
  dashed, and still show when you click a node. Records that no dependency mentions are
  gray and belong to no community.

## Most critical nodes

The side panel ranks nodes by **datasets downstream**: how many datasets would be affected,
directly or through a chain, if that node failed. It is traced through the `dependencies`
records only, at the level chosen in "Dependencies traced" (default: high and critical).

Direction: a dependency record reads "source *relationship* target". The source depends on
the target (`Requires`), except when the relationship starts with funds, produces,
calibrates, validates, provides, supports or feeds; then the target depends on the source.

**Risk-weighted** multiplies datasets downstream by a rough chance of failure read from the
record. The scales are a starting point, set in `likelihood()` in `index.html`:

| Type | Field | Scale |
|---|---|---|
| Dataset | R* composite score | score / 100 |
| Person | `careerStatus.separationRisk.level` | high 0.7, medium 0.4, low 0.15; plus 0.2 with no successor identified |
| Funding source | `stabilityAssessment.fundingStability` | at risk 0.8, uncertain 0.5, stable 0.15 |
| System | `riskAssessment.overallRiskLevel` | critical 0.9, high 0.7, medium 0.4, low 0.15 |
| Organization | `continuityAndRisk.organizationalRiskLevel` | as for systems |

"Size by: Downstream datasets" sizes the nodes by the same count.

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
| `llm/datasets.md`, `people.md`, ... | One table per record type: main figures and a link to each record's file |
| `llm/records/<id>.md` | One small file per record: key facts, criticality, every link |
| `sitemap.xml` | The addresses above, for search engines |
| `llm/dependencies.md` | Every dependency as "X depends on Y" |
| `llm/criticality.md` | Downstream reach and risk-weighted rank for every record |
| `llm/communities.md` | Louvain groups and the links that cross between them |
| `llm/graph.json` | Compact nodes and links |

On the page, "Use with AI assistants" explains all of this to visitors and has a question box
with "Ask Claude", "Ask ChatGPT" and "Copy prompt" buttons. The buttons open
`https://claude.ai/new?q=...` and `https://chatgpt.com/?hints=search&q=...` with a prompt that
holds only the question and the address of `llms.txt`; no data goes in the prompt, so it does
not grow with the data. Some assistants (Claude among them) refuse to open an address that
arrives in a pre-filled prompt. The prompt tells the assistant to say so, and the visitor then
sends the address as their own message ("Copy index address"), after which it is allowed.

To use it by hand, give the assistant the address of `llms.txt` and ask your question, for example:
"Read https://<user>.github.io/<repo>/llms.txt and tell me which datasets are affected if the
gauge QC lead leaves."

These files are generated from `data/kg.json`. `tools/sheet_to_json.py` rebuilds them every
time it runs; to rebuild them alone, or after moving the site to another address:

```
python tools/build_llm_files.py --base-url https://<user>.github.io/<repo>/
```

Commit `llms.txt`, `llms-full.txt`, `sitemap.xml` and the `llm/` folder along with `data/kg.json`.
The files are split so that each stays small as the data grows: an assistant reads the index,
a table, and only the record files a question needs. Community
detection in these files needs `pip install networkx`; without it that one file says so.

The record-type icons are from Font Awesome Free (https://fontawesome.com), icons licensed
CC BY 4.0; the SVG paths are embedded in `index.html`.
