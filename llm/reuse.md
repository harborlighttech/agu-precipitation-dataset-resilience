# Reusing the graph as linked data (JSON-LD)

> **SYNTHETIC TEST DATA. Every organization, dataset, person, score and relationship in this file is invented.** Do not present any of it as fact about real datasets, organizations or people.

The whole knowledge graph is one public JSON-LD file. Anyone may load it into an RDF store, a graph
library or a script. This page says where it is and how to read it.

## Addresses
- The graph described by the files beside this one: https://harborlighttech.github.io/agu-precipitation-dataset-resilience/data/kg.jsonld  (68 records, 103 dependencies)
- The workshop graph (real precipitation datasets, pseudonymized people, every R* and UReDI assessment): https://harborlighttech.github.io/agu-precipitation-dataset-resilience/data/precip.jsonld
- The evidence behind the workshop graph (evidence items, gap items, research runs; large): https://harborlighttech.github.io/agu-precipitation-dataset-resilience/data/precip-evidence.jsonld
- The vocabulary (definitions of this project's own classes and properties):
  - as a page: https://harborlighttech.github.io/agu-precipitation-dataset-resilience/ontology/
  - as a diagram of the classes, their superclasses and subclasses, and the properties that connect them (needs JavaScript): https://harborlighttech.github.io/agu-precipitation-dataset-resilience/ontology/diagram.html
  - as Turtle: https://harborlighttech.github.io/agu-precipitation-dataset-resilience/ontology/precip-dataset-risk.ttl
  - as JSON-LD: https://harborlighttech.github.io/agu-precipitation-dataset-resilience/ontology/precip-dataset-risk.jsonld
- The JSON-LD context on its own: https://harborlighttech.github.io/agu-precipitation-dataset-resilience/ontology/context.jsonld
- Crosswalk from the earlier JSON fields to the JSON-LD properties: https://harborlighttech.github.io/agu-precipitation-dataset-resilience/crosswalk/ (CSV: https://harborlighttech.github.io/agu-precipitation-dataset-resilience/crosswalk/crosswalk.csv)
- Crosswalk from the workshop's dataset export and score files to the workshop graph: https://harborlighttech.github.io/agu-precipitation-dataset-resilience/crosswalk/workshop.html (CSV: https://harborlighttech.github.io/agu-precipitation-dataset-resilience/crosswalk/workshop.csv)
- The earlier plain JSON, still published: https://harborlighttech.github.io/agu-precipitation-dataset-resilience/data/kg.json

## Vocabularies
- schema.org is the default: a term with no prefix is `https://schema.org/<term>`.
- `pdr:` is this project's vocabulary, namespace `urn:org:agu:precip-dataset-risk:vocab:`. It is used only where
  schema.org has no good match. The namespace is a URN and cannot be opened; read the definitions in the vocabulary files.
- `prov:` is W3C PROV (`prov:wasDerivedFrom` between datasets).
- Dataset fields follow Science-on-Schema.org 1.3.0 where it has a recommendation.

## Record types
| Record | @type |
|---|---|
| Dataset | `Dataset` (schema.org) |
| Person | `Person` |
| Organization | `Organization` |
| Funding source | `FundingAgency` |
| System | `pdr:System` |
| Instrument | `pdr:Instrument` |
| Platform | `pdr:Platform` |
| Dependency | `pdr:Dependency` |

One more `Dataset` node, with the address of the file as its `@id`, describes the knowledge graph itself
(name, version, schemaVersion, dateModified, license, `pdr:isSyntheticData`).

## Identifiers
- A record's `@id` is its DOI or ROR where it has one, otherwise `urn:org:agu:precip-dataset-risk:{concept}:{uuid}`.
- Every record has `identifier` entries of type `PropertyValue`. The one with `name` "Record id" holds the short id
  used in the other files here (`ds-...`, `p-...`, `sys-...`). A DOI entry has `propertyID`
  `https://registry.identifiers.org/registry/doi`, `value` `doi:10...`, and `pdr:pidProvider`.
- Records point at each other by `@id`. Properties of this vocabulary that hold a link are declared `@id`-typed in
  the context, so their values are plain strings in the file but IRIs once parsed.

## Patterns to know
- Dependencies: a `pdr:Dependency` has `pdr:dependencySource`, `pdr:dependencyTarget`, `pdr:relationshipType`,
  `pdr:criticality`, and sometimes `pdr:dependencyRole`. The source depends on the target, except when the relationship
  type starts with funds, produces, calibrates, validates, provides, supports or feeds; then the target depends on the source.
  There is one Dependency per pair of records.
- R* assessment: each dataset has `review` pointing to a `Review`. `reviewRating` is the composite score
  (`ratingValue`, 0 to 100, higher means more vulnerable). `pdr:componentRating` holds four `Rating` nodes with
  `reviewAspect` D, P, RRS or DIRS. Each of those has `pdr:factorRating` nodes, one per checklist condition, with
  `pdr:factorPresent`. `bestRating` and `worstRating` say which end is good (for RRS, 100 is best).
  `pdr:overallRiskLevel` on the Review is the assessor's label. `pdr:usesFramework` points to the description of the method.
- Links that need extra facts are wrapped in a `Role`: for example `pdr:primaryArchive` → `Role` → `pdr:primaryArchive`
  (the organization) with `pdr:archiveLevel` beside it. The same is done for secondary archives, international partners,
  a person's secondary affiliations and the datasets and systems a person is critical to.
- Yes/No facts are `true` / `false`. Empty fields are absent.
- People are pseudonymized: role labels as names, no personal identifiers.

## Example: load and query with Python (rdflib)
```python
from rdflib import Graph
g = Graph()
g.parse("https://harborlighttech.github.io/agu-precipitation-dataset-resilience/data/kg.jsonld", format="json-ld")
g.parse("https://harborlighttech.github.io/agu-precipitation-dataset-resilience/ontology/precip-dataset-risk.ttl", format="turtle")   # optional: labels and definitions

q = """
PREFIX schema: <https://schema.org/>
PREFIX pdr: <urn:org:agu:precip-dataset-risk:vocab:>
SELECT ?name ?score ?level WHERE {
  ?ds a schema:Dataset ; schema:name ?name ; schema:review ?r .
  ?r schema:reviewRating/schema:ratingValue ?score ; pdr:overallRiskLevel ?level .
} ORDER BY DESC(?score)
"""
for name, score, level in g.query(q):
    print(name, score, level)
```

What a dataset critically depends on (remember the direction rule above):
```sparql
PREFIX schema: <https://schema.org/>
PREFIX pdr: <urn:org:agu:precip-dataset-risk:vocab:>
SELECT ?dataset ?needs ?relationship WHERE {
  ?d a pdr:Dependency ; pdr:dependencySource ?s ; pdr:dependencyTarget ?t ; pdr:criticality "Critical" .
  OPTIONAL { ?d pdr:relationshipType ?relationship }
  ?s a schema:Dataset ; schema:name ?dataset . ?t schema:name ?needs .
  FILTER(!BOUND(?relationship) || !REGEX(?relationship, "^(funds|produces|calibrates|validates|provides|supports|feeds)", "i"))
}
```

In JavaScript the file is ordinary JSON: `(await (await fetch(url)).json())["@graph"]` is the list of nodes, and the
web page at https://harborlighttech.github.io/agu-precipitation-dataset-resilience/ reads it that way. Use a JSON-LD library (jsonld.js) if you need expanded IRIs.

## When helping someone reuse it
- Point them to the graph and the vocabulary addresses above, and to the crosswalk if they know the earlier JSON.
- Look terms up in the vocabulary before explaining them; do not guess what a `pdr:` property means.
- The figures in criticality.md and communities.md (datasets downstream, risk-weighted, communities) are computed by
  this site from the graph; they are not stored in the JSON-LD.
- The current file holds synthetic test data. Say so; the structure and vocabulary are what can be reused.
