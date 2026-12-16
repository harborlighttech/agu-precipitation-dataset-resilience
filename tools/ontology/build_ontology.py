#!/usr/bin/env python3
"""Write the project ontology as Turtle and JSON-LD from terms.txt.

    python3 tools/ontology/build_ontology.py

Output: ontology/precip-dataset-risk.ttl, ontology/precip-dataset-risk.jsonld,
ontology/context.jsonld and ontology/index.html (a readable term list).
"""
import datetime, html, json, os, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import mapping as M

ROOT = os.path.abspath(os.path.join(M.HERE, "..", ".."))
OUT = os.path.join(ROOT, "ontology")
ONT = M.VOCAB.rstrip(":")
VERSION = "0.1.0"
XSD = {"s": "xsd:string", "b": "xsd:boolean", "d": "xsd:date", "n": "xsd:decimal", "i": "xsd:integer", "u": "xsd:anyURI"}
PREFIXES = {"pdr": M.VOCAB, "schema": "https://schema.org/", "rdf": "http://www.w3.org/1999/02/22-rdf-syntax-ns#",
            "rdfs": "http://www.w3.org/2000/01/rdf-schema#", "owl": "http://www.w3.org/2002/07/owl#",
            "xsd": "http://www.w3.org/2001/XMLSchema#", "dcterms": "http://purl.org/dc/terms/",
            "prov": "http://www.w3.org/ns/prov#", "vann": "http://purl.org/vocab/vann/"}
TITLE = "AGU Precipitation Dataset Risk vocabulary"
ABOUT = ("Classes and properties for describing the resilience and risk of US federal precipitation datasets: "
         "the people, organizations, systems, instruments, platforms and funding they depend on, and the R* "
         "vulnerability assessment. It extends schema.org; terms are defined here only where schema.org has no good match.")


def label(name):
    words = re.sub(r"(?<=[a-z0-9])(?=[A-Z])", " ", name).split()
    out = [w if (w.isupper() and len(w) > 1) else w.lower() for w in words]
    out[0] = out[0] if out[0].isupper() else out[0].capitalize()
    return " ".join(out)


def q(name):
    return name if ":" in name else "pdr:" + name


def lit(s):
    return '"' + s.replace("\\", "\\\\").replace('"', '\\"') + '"'


def domains(t):
    if t["name"] in M.DOMAIN_OVERRIDE:
        return M.DOMAIN_OVERRIDE[t["name"]]
    d = sorted({M.node_class(c, p) for c, p in t["hits"]})
    for extra in M.MANUAL_DOMAIN.get(t["name"], []) + M.EXTRA_DOMAIN.get(t["name"], []):
        if extra not in d:
            d.append(extra)
    return d


def build():
    terms, pathmap, paths, problems = M.load()
    if problems:
        sys.exit("terms.txt problems:\n  " + "\n  ".join(problems))
    today = datetime.date.today().isoformat()
    classes = [t for t in terms.values() if t["kind"] == "C"]
    props = [t for t in terms.values() if t["kind"] != "C"]
    missing = [t["name"] for t in props if not domains(t)]
    if missing:
        sys.exit("properties with no domain: " + ", ".join(missing))

    ttl = [f"@prefix {p}: <{u}> ." for p, u in PREFIXES.items()]
    ttl += ["", f"<{ONT}> a owl:Ontology ;", f'    dcterms:title "{TITLE}" ;', "    dcterms:description " + json.dumps(ABOUT) + " ;",
            f'    owl:versionInfo "{VERSION}" ;', f'    dcterms:modified "{today}"^^xsd:date ;',
            '    vann:preferredNamespacePrefix "pdr" ;', f'    vann:preferredNamespaceUri "{M.VOCAB}" ;',
            "    dcterms:license <https://creativecommons.org/publicdomain/zero/1.0/> .", "", "# ---- Classes", ""]
    graph = [{"@id": ONT, "@type": "owl:Ontology", "dcterms:title": TITLE, "dcterms:description": ABOUT,
              "owl:versionInfo": VERSION, "dcterms:modified": {"@value": today, "@type": "xsd:date"},
              "vann:preferredNamespacePrefix": "pdr", "vann:preferredNamespaceUri": M.VOCAB,
              "dcterms:license": {"@id": "https://creativecommons.org/publicdomain/zero/1.0/"}}]
    for t in classes:
        ttl += [f"pdr:{t['name']} a rdfs:Class ;", f"    rdfs:label {lit(label(t['name']))} ;",
                f"    rdfs:comment {lit(t['definition'])} ;", f"    rdfs:subClassOf {q(t['parent'])} ;",
                f"    rdfs:isDefinedBy <{ONT}> .", ""]
        graph.append({"@id": "pdr:" + t["name"], "@type": "rdfs:Class", "rdfs:label": label(t["name"]),
                      "rdfs:comment": t["definition"], "rdfs:subClassOf": {"@id": q(t["parent"])},
                      "rdfs:isDefinedBy": {"@id": ONT}})
    ttl += ["# ---- Properties", ""]
    for t in props:
        rng = XSD[t["range"]] if t["kind"] == "D" else q(t["range"])
        lines = [f"pdr:{t['name']} a rdf:Property ;", f"    rdfs:label {lit(label(t['name']))} ;",
                 f"    rdfs:comment {lit(t['definition'])} ;"]
        node = {"@id": "pdr:" + t["name"], "@type": "rdf:Property", "rdfs:label": label(t["name"]),
                "rdfs:comment": t["definition"]}
        if t["parent"].startswith("~"):
            lines.append(f"    rdfs:seeAlso {t['parent'][1:]} ;"); node["rdfs:seeAlso"] = {"@id": t["parent"][1:]}
        elif t["parent"]:
            lines.append(f"    rdfs:subPropertyOf {q(t['parent'])} ;"); node["rdfs:subPropertyOf"] = {"@id": q(t["parent"])}
        d = domains(t)
        lines.append("    schema:domainIncludes " + ", ".join(d) + " ;")
        lines.append(f"    schema:rangeIncludes {rng} ;")
        lines.append(f"    rdfs:isDefinedBy <{ONT}> .")
        node.update({"schema:domainIncludes": [{"@id": x} for x in d], "schema:rangeIncludes": {"@id": rng},
                     "rdfs:isDefinedBy": {"@id": ONT}})
        ttl += lines + [""]
        graph.append(node)

    os.makedirs(OUT, exist_ok=True)
    open(os.path.join(OUT, "precip-dataset-risk.ttl"), "w", encoding="utf-8").write("\n".join(ttl))
    json.dump({"@context": PREFIXES, "@graph": graph}, open(os.path.join(OUT, "precip-dataset-risk.jsonld"), "w", encoding="utf-8"),
              indent=1, ensure_ascii=False)
    json.dump({"@context": data_context(terms)}, open(os.path.join(OUT, "context.jsonld"), "w", encoding="utf-8"), indent=1)
    write_html(classes, props, today)
    print(f"ontology: {len(classes)} classes, {len(props)} properties -> {OUT}")
    return terms


def data_context(terms):
    """The @context used by data/kg.jsonld: schema.org as the default vocabulary, plus value types for own terms."""
    ctx = {"@vocab": "https://schema.org/", "pdr": M.VOCAB, "prov": PREFIXES["prov"], "xsd": PREFIXES["xsd"]}
    for t in terms.values():
        if t["kind"] == "O":
            ctx["pdr:" + t["name"]] = {"@type": "@id"}
        elif t["kind"] == "D" and t["range"] in ("d", "u"):
            ctx["pdr:" + t["name"]] = {"@type": XSD[t["range"]]}
    ctx["prov:wasDerivedFrom"] = {"@type": "@id"}
    return ctx


def write_html(classes, props, today):
    e = html.escape
    def rows(items, is_class):
        out = []
        for t in sorted(items, key=lambda t: t["name"].lower()):
            if is_class:
                extra = f"<td>{e(q(t['parent']))}</td>"
            else:
                rel = ("narrower than " + q(t["parent"])) if t["parent"] and not t["parent"].startswith("~") else \
                      ("related to " + t["parent"][1:]) if t["parent"] else ""
                rng = XSD[t["range"]] if t["kind"] == "D" else q(t["range"])
                extra = f"<td>{e(', '.join(domains(t)))}</td><td>{e(rng)}</td><td>{e(rel)}</td>"
            out.append(f"<tr id='{e(t['name'])}'><th scope='row'>pdr:{e(t['name'])}</th><td>{e(t['definition'])}</td>{extra}</tr>")
        return "\n".join(out)
    page = f"""<!doctype html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>{e(TITLE)}</title>
<link rel="alternate" type="text/turtle" href="precip-dataset-risk.ttl">
<link rel="alternate" type="application/ld+json" href="precip-dataset-risk.jsonld">
<style>
@font-face{{font-family:Montserrat;src:url(../lib/fonts/montserrat-latin-wght-normal.woff2) format("woff2");font-weight:100 900}}
@font-face{{font-family:Lora;src:url(../lib/fonts/lora-latin-wght-normal.woff2) format("woff2");font-weight:400 700}}
body{{font-family:Lora,Georgia,serif;color:#244C5A;margin:0;line-height:1.5}}
main{{max-width:1100px;margin:0 auto;padding:24px 20px 60px}}
h1,h2,th,nav{{font-family:Montserrat,system-ui,sans-serif}} h1{{font-size:1.7rem;margin:.2em 0}} h2{{margin-top:2em}}
a{{color:#007DBA}} code{{background:#F5F7F8;padding:1px 5px;border-radius:3px;font-size:.9em}}
.wrap{{overflow-x:auto}} table{{border-collapse:collapse;width:100%;font-size:.92rem}}
th,td{{text-align:left;vertical-align:top;padding:7px 10px;border-bottom:1px solid #D5DFE3}}
thead th{{background:#E4F2FA;position:sticky;top:0}} tbody th{{font-weight:600;white-space:nowrap}}
</style></head><body><main>
<nav><a href="../">Back to the knowledge graph</a> · <a href="diagram.html">Conceptual model (diagram of the classes)</a></nav>
<h1>{e(TITLE)}</h1>
<p>{e(ABOUT)}</p>
<p>Namespace: <code>{e(M.VOCAB)}</code> (prefix <code>pdr</code>). Version {VERSION}, generated {today}.
Download: <a href="precip-dataset-risk.ttl">Turtle</a>, <a href="precip-dataset-risk.jsonld">JSON-LD</a>,
<a href="context.jsonld">JSON-LD context for the data</a>. The data that use it: <a href="../data/kg.jsonld">data/kg.jsonld</a>.
The data that use it: <a href="../data/precip.jsonld">the workshop graph</a> and its <a href="../data/precip-evidence.jsonld">evidence file</a>, and the synthetic test graph above.
Crosswalks: <a href="../crosswalk/workshop.html">workshop export and scores</a>, <a href="../crosswalk/">earlier JSON</a>.</p>
<p>The namespace is a URN, so a term's address cannot be opened in a browser; this page and the files above are where the terms are defined.</p>
<h2>Classes ({len(classes)})</h2>
<div class="wrap"><table><thead><tr><th>Class</th><th>Definition</th><th>Parent class</th></tr></thead><tbody>
{rows(classes, True)}
</tbody></table></div>
<h2>Properties ({len(props)})</h2>
<div class="wrap"><table><thead><tr><th>Property</th><th>Definition</th><th>Used on</th><th>Value</th><th>schema.org relation</th></tr></thead><tbody>
{rows(props, False)}
</tbody></table></div>
</main></body></html>"""
    open(os.path.join(OUT, "index.html"), "w", encoding="utf-8").write(page)


if __name__ == "__main__":
    build()
