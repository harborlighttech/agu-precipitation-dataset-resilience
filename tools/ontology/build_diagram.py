#!/usr/bin/env python3
"""Draw the conceptual model of the vocabulary: ontology/diagram.html.

The page shows every class the graphs use as a tree of "is a kind of" (subclass) relationships, from schema:Thing
down to this project's own classes, and draws the properties that connect one class to another as arrows.

Where the content comes from:
  - the project's classes, their parents and definitions, and the properties that link two classes (a property's
    domain and range): ontology/precip-dataset-risk.jsonld, so run tools/ontology/build_ontology.py first;
  - the schema.org classes above them: SCHEMA_PARENT below (checked against schema.org release 29.0);
  - the schema.org and PROV properties the graphs use between classes: SCHEMA_LINKS below. Each one is checked
    against data/kg.jsonld and data/precip.jsonld, and the build stops if the data no longer uses it.

Run:  python tools/ontology/build_diagram.py
"""
import html, json, os, sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(os.path.dirname(HERE))
SCHEMA_PARENT = {"Thing": None, "Intangible": "Thing", "CreativeWork": "Thing", "Event": "Thing", "Person": "Thing", "Organization": "Thing", "Action": "Thing",
                 "Dataset": "CreativeWork", "DigitalDocument": "CreativeWork", "MediaObject": "CreativeWork", "Review": "CreativeWork", "Claim": "CreativeWork",
                 "Rating": "Intangible", "Role": "Intangible", "DefinedTerm": "Intangible", "StructuredValue": "Intangible", "MonetaryAmount": "StructuredValue",
                 "Project": "Organization", "FundingAgency": "Project", "OrganizeAction": "Action", "PlanAction": "OrganizeAction", "SearchAction": "Action"}
SCHEMA_NOTE = {"Thing": "The most general class. Everything is a Thing.", "Intangible": "Things that are not physical objects, such as ratings and roles.",
               "CreativeWork": "Something authored or published: a dataset, a document, a review.", "Event": "Something that happens at a certain time.",
               "Person": "A person. In the workshop graph people are shown by role and a code, not by name.", "Organization": "An organization such as an agency, a centre or a university.",
               "Action": "Something done by someone.", "Dataset": "A body of structured data. The central class of the graph.", "DigitalDocument": "An electronic document, such as a data management plan.",
               "MediaObject": "A file or file format.", "Review": "An assessment of something. Each R* or UReDI assessment of a dataset is a Review.", "Claim": "A statement that something is the case.",
               "Rating": "A score. The R* composite, each component and each checklist condition is a Rating.", "Role": "A position someone or something holds in relation to another thing, with its own details.",
               "DefinedTerm": "A term with a formal definition.", "StructuredValue": "A value with several parts.", "MonetaryAmount": "An amount of money.",
               "Project": "An organized effort; schema.org places funding agencies under it.", "FundingAgency": "An organization that funds work. A funder in the graph is an Organization and a FundingAgency.",
               "OrganizeAction": "The act of arranging or planning.", "PlanAction": "The act of planning something for the future.", "SearchAction": "The act of searching for something."}
# (from class, property, to class): schema.org and PROV properties the graphs use between classes
SCHEMA_LINKS = [("schema:Dataset", "isBasedOn", "schema:Dataset"), ("schema:Dataset", "prov:wasDerivedFrom", "schema:Dataset"), ("schema:Dataset", "prov:wasRevisionOf", "schema:Dataset"),
                ("schema:Dataset", "creator", "schema:Person"), ("schema:Dataset", "contributor", "schema:Person"), ("schema:Dataset", "contributor", "schema:Organization"),
                ("schema:Dataset", "maintainer", "schema:Organization"), ("schema:Dataset", "review", "schema:Review"), ("schema:Dataset", "measurementTechnique", "pdr:Instrument"),
                ("schema:Dataset", "measurementTechnique", "pdr:Platform"), ("schema:Review", "itemReviewed", "schema:Dataset"), ("schema:Review", "author", "schema:Person"),
                ("schema:Review", "reviewRating", "schema:Rating"), ("schema:Person", "affiliation", "schema:Organization"), ("schema:Person", "worksFor", "schema:Organization"),
                ("schema:Organization", "parentOrganization", "schema:Organization"), ("schema:Organization", "funder", "schema:FundingAgency"), ("pdr:System", "funder", "schema:FundingAgency"),
                ("pdr:System", "provider", "schema:Organization"), ("pdr:System", "publisher", "schema:Organization"), ("pdr:System", "maintainer", "schema:Person"),
                ("pdr:VulnerabilityFramework", "author", "schema:Person")]
LITERAL = {"schema:Text", "schema:Number", "schema:Boolean", "schema:Date", "schema:DateTime", "schema:URL", "schema:Integer", "schema:Float"}


def arr(v):
    return [] if v is None else v if isinstance(v, list) else [v]


def ids(v):
    return [x["@id"] for x in arr(v) if isinstance(x, dict) and "@id" in x]


def used_in_data():
    """(type, property, type) triples found in the published graphs, to check SCHEMA_LINKS against."""
    found = set()
    for name in ("kg.jsonld", "precip.jsonld"):
        doc = json.load(open(os.path.join(ROOT, "data", name), encoding="utf-8"))
        index = {}

        def collect(v):
            if isinstance(v, list):
                for x in v:
                    collect(x)
            elif isinstance(v, dict):
                if "@id" in v and len(v) > 1:
                    index[v["@id"]] = v
                for x in v.values():
                    collect(x)
        collect(doc["@graph"])
        types = lambda n: [t if ":" in t else "schema:" + t for t in arr(n.get("@type"))]
        for node in index.values():
            for k, v in node.items():
                if k.startswith("@"):
                    continue
                for x in arr(v):
                    tgt = x if isinstance(x, dict) and "@type" in x else index.get(x.get("@id")) if isinstance(x, dict) else index.get(x) if isinstance(x, str) else None
                    if tgt:
                        found.update((a, k, b) for a in types(node) for b in types(tgt))
    return found


def build():
    onto = json.load(open(os.path.join(ROOT, "ontology", "precip-dataset-risk.jsonld"), encoding="utf-8"))["@graph"]
    meta = next(x for x in onto if x.get("@type") == "owl:Ontology")
    classes, attrs, links = {}, {}, {}
    for c, parent in SCHEMA_PARENT.items():
        classes["schema:" + c] = {"id": "schema:" + c, "label": c, "own": False, "parent": "schema:" + parent if parent else None, "note": SCHEMA_NOTE[c]}
    for x in onto:
        if x.get("@type") == "rdfs:Class":
            parent = ids(x.get("rdfs:subClassOf"))[0]
            if parent not in classes and not parent.startswith("pdr:"):
                sys.exit(f"{x['@id']} has parent {parent}, which SCHEMA_PARENT does not place. Add it there.")
            classes[x["@id"]] = {"id": x["@id"], "label": x.get("rdfs:label") or x["@id"][4:], "own": True, "parent": parent, "note": x.get("rdfs:comment", "")}

    def link(a, prop, b, vocab, note=""):
        if a in classes and b in classes:
            links.setdefault((a, b), []).append({"name": prop, "vocab": vocab, "note": note})
    for x in onto:
        if x.get("@type") != "rdf:Property":
            continue
        for d in ids(x.get("schema:domainIncludes")):
            for r in ids(x.get("schema:rangeIncludes")):
                if r.startswith("xsd:") or r in LITERAL:
                    attrs[d] = attrs.get(d, 0) + 1
                else:
                    link(d, x["@id"], r, "pdr", x.get("rdfs:comment", ""))
    data = used_in_data()
    for a, prop, b in SCHEMA_LINKS:
        if (a, prop, b) not in data:
            sys.exit(f"SCHEMA_LINKS has {a} {prop} {b}, but the published graphs do not use it. Remove or correct it.")
        link(a, prop if ":" in prop else "schema:" + prop, b, "prov" if prop.startswith("prov:") else "schema")
    for c in classes.values():
        c["attributes"] = attrs.get(c["id"], 0)
    edges = [{"s": a, "t": b, "props": sorted(p, key=lambda x: x["name"])} for (a, b), p in sorted(links.items())]
    model = {"classes": list(classes.values()), "edges": edges, "version": meta.get("owl:versionInfo", ""), "modified": (meta.get("dcterms:modified") or {}).get("@value", "")}
    page = PAGE.replace("__MODEL__", json.dumps(model, ensure_ascii=False).replace("</", "<\\/")) \
               .replace("__COUNTS__", html.escape(f"{sum(1 for c in classes.values() if c['own'])} project classes, {sum(1 for c in classes.values() if not c['own'])} schema.org classes, "
                                                  f"{sum(len(e['props']) for e in edges)} connecting properties between {len(edges)} pairs of classes"))
    open(os.path.join(ROOT, "ontology", "diagram.html"), "w", encoding="utf-8").write(page)
    return model


PAGE = r"""<!doctype html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>Conceptual model · AGU Precipitation Dataset Risk vocabulary</title>
<style>
@font-face{font-family:Montserrat;src:url(../lib/fonts/montserrat-latin-wght-normal.woff2) format("woff2");font-weight:100 900}
@font-face{font-family:Lora;src:url(../lib/fonts/lora-latin-wght-normal.woff2) format("woff2");font-weight:400 700}
:root{--ink:#244C5A;--ink2:#587380;--line:#D5DFE3;--page:#F5F7F8;--blue:#007DBA;--own:#007DBA;--pdr:#B4531F;--schema:#5B4B9A}
*{box-sizing:border-box} html,body{height:100%}
body{margin:0;font:400 14px/1.45 Montserrat,system-ui,sans-serif;color:var(--ink);display:flex;flex-direction:column;background:var(--page)}
header{background:#fff;border-top:4px solid var(--blue);border-bottom:1px solid var(--line);padding:12px 20px 10px}
header nav{font-size:12px} a{color:var(--blue)}
h1{font-size:22px;font-weight:800;letter-spacing:-.02em;margin:4px 0 2px}
header p{margin:2px 0;color:var(--ink2);font-size:13px;max-width:1100px}
.bar{display:flex;flex-wrap:wrap;gap:8px 18px;align-items:center;margin-top:8px;font-size:12.5px}
.bar label{display:flex;gap:6px;align-items:center;cursor:pointer}
.key{display:flex;gap:6px;align-items:center}
.sw{display:inline-block;width:26px;height:14px;border-radius:3px;border:1.5px solid var(--own)} .sw.own{background:var(--own)} .sw.sch{background:#fff;border-color:#8FA3AD}
.ln{display:inline-block;width:26px;height:0;border-top:2px solid #9FB1BA} .ln.pdr{border-color:var(--pdr)} .ln.schema{border-color:var(--schema);border-top-style:dashed}
button{font:600 11px Montserrat,sans-serif;letter-spacing:.06em;text-transform:uppercase;border:1px solid var(--line);background:#fff;color:var(--ink);border-radius:4px;padding:6px 10px;cursor:pointer}
main{flex:1;display:flex;min-height:0}
#stage{flex:1;position:relative;min-width:0;background:#fff}
svg{width:100%;height:100%;display:block;cursor:grab}
aside{width:360px;max-width:44vw;background:#fff;border-left:1px solid var(--line);overflow:auto;padding:16px 18px 28px;font-size:13px}
aside h2{font-size:17px;font-weight:800;letter-spacing:-.02em;margin:0 0 2px} aside h3{font-size:10.5px;letter-spacing:.07em;text-transform:uppercase;color:var(--ink2);margin:16px 0 4px;border-bottom:1px solid var(--line);padding-bottom:3px}
aside p{margin:6px 0;font-family:Lora,Georgia,serif;font-size:14px;color:var(--ink2)} aside ul{margin:4px 0;padding-left:18px} aside li{margin:4px 0}
aside a{cursor:pointer;text-decoration:underline} .muted{color:var(--ink2)} code{font:500 12px ui-monospace,Menlo,Consolas,monospace}
.pill{display:inline-block;border:1px solid var(--line);border-radius:10px;padding:1px 8px;font-size:11px;font-weight:600;margin-right:4px}
.tree{fill:none;stroke:#9FB1BA;stroke-width:1.6}
.box rect{stroke-width:1.5;rx:4} .box.own rect{fill:var(--own);stroke:var(--own)} .box.sch rect{fill:#fff;stroke:#8FA3AD}
.box text{font:600 12px Montserrat,sans-serif;dominant-baseline:central;pointer-events:none} .box.own text{fill:#fff} .box.sch text{fill:var(--ink)}
.box{cursor:pointer} .box.dim{opacity:.22} .box.sel rect{stroke:#111;stroke-width:2.5}
.edge{fill:none;stroke-width:1.2;opacity:.26} .edge.pdr{stroke:var(--pdr)} .edge.schema{stroke:var(--schema);stroke-dasharray:5 3}
.edge.on{opacity:1;stroke-width:2.2} .edge.off{opacity:.05}
.elabel{font:600 10.5px Montserrat,sans-serif;paint-order:stroke;stroke:#fff;stroke-width:4px;stroke-linejoin:round} .elabel.pdr{fill:var(--pdr)} .elabel.schema{fill:var(--schema)}
#zoom{position:absolute;right:14px;bottom:14px;display:flex;flex-direction:column;gap:4px} #zoom button{width:34px;height:34px;padding:0;font-size:16px}
@media (max-width:760px){main{flex-direction:column} aside{width:auto;max-width:none;border-left:0;border-top:1px solid var(--line);max-height:42vh}}
</style></head><body>
<header>
  <nav><a href="../">Back to the knowledge graph</a> · <a href="./">The vocabulary as a table</a></nav>
  <h1>Conceptual model</h1>
  <p>How the classes of the knowledge graph fit together. The tree reads left to right: each class is a kind of the class to its left (its superclass), so the classes to its right are its subclasses. Arrows are properties that connect a record of one class to a record of another. Click a class to see its definition and what it connects to.</p>
  <p class="muted">__COUNTS__.</p>
  <div class="bar">
    <span class="key"><span class="sw own"></span>Class defined by this project (pdr)</span>
    <span class="key"><span class="sw sch"></span>schema.org class</span>
    <span class="key"><span class="ln"></span>is a kind of (subclass)</span>
    <label><input type="checkbox" id="showPdr" checked><span class="ln pdr"></span>connecting properties from this project</label>
    <label><input type="checkbox" id="showSchema" checked><span class="ln schema"></span>schema.org and PROV properties the graphs use</label>
    <button id="reset" type="button">Clear selection</button>
  </div>
</header>
<main>
  <div id="stage"><svg id="svg" role="img" aria-label="Diagram of the classes of the vocabulary, their superclass and subclass relationships, and the properties that connect them"><defs>
      <marker id="a-pdr" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0 0L10 5L0 10z" fill="#B4531F"/></marker>
      <marker id="a-schema" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0 0L10 5L0 10z" fill="#5B4B9A"/></marker>
    </defs><g id="view"><g id="trees"></g><g id="edges"></g><g id="boxes"></g><g id="labels"></g></g></svg>
    <div id="zoom"><button id="zin" type="button" aria-label="Zoom in">+</button><button id="zout" type="button" aria-label="Zoom out">−</button><button id="zfit" type="button" aria-label="Fit the diagram">⤢</button></div>
  </div>
  <aside id="panel"></aside>
</main>
<script src="../lib/d3.min.js"></script>
<script>
const MODEL = __MODEL__;
const $ = id => document.getElementById(id), esc = s => String(s).replace(/[&<>"]/g, c => ({ "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;" }[c]));
const byId = new Map(MODEL.classes.map(c => [c.id, c]));
const short = id => id.replace(/^schema:/, "");
MODEL.classes.forEach(c => { c.text = c.own ? "pdr:" + c.id.slice(4) : c.id.slice(7); c.w = Math.round(c.text.length * 7.3 + 18); c.h = 24; });

/* layout: the subclass tree, left to right */
const root = d3.stratify().id(d => d.id).parentId(d => d.parent)(MODEL.classes);
root.sort((a, b) => (b.height - a.height) || (a.data.own - b.data.own) || a.data.text.localeCompare(b.data.text));
d3.tree().nodeSize([36, 300]).separation((a, b) => a.parent === b.parent ? 1 : 1.35)(root);
root.each(n => { n.data.x = n.y; n.data.y = n.x; n.data.node = n; });

const svg = d3.select("#svg"), view = d3.select("#view");
const zoom = d3.zoom().scaleExtent([0.2, 4]).on("zoom", ev => view.attr("transform", ev.transform));
svg.call(zoom).on("click", () => select(null));

d3.select("#trees").selectAll("path").data(root.links()).join("path").attr("class", "tree")
  .attr("d", l => { const s = l.source.data, t = l.target.data, mx = s.x + s.w + (t.x - s.x - s.w) / 2; return `M${s.x + s.w},${s.y}H${mx}V${t.y}H${t.x}`; });

/* a connecting property is drawn as a curve from the edge of one box to the edge of the other */
const pairs = [];
for (const e of MODEL.edges) for (const vocab of ["pdr", "schema"]) {
  const props = e.props.filter(p => (p.vocab === "pdr") === (vocab === "pdr"));
  if (props.length) pairs.push({ s: byId.get(e.s), t: byId.get(e.t), vocab, props, key: e.s + ">" + e.t + ">" + vocab });
}
const clip = (c, tx, ty) => {            // where the line from the box centre toward (tx, ty) leaves the box
  const cx = c.x + c.w / 2, cy = c.y, dx = tx - cx, dy = ty - cy, hw = c.w / 2 + 2, hh = c.h / 2 + 2;
  if (!dx && !dy) return [cx, cy];
  const k = Math.min(dx ? hw / Math.abs(dx) : Infinity, dy ? hh / Math.abs(dy) : Infinity);
  return [cx + dx * k, cy + dy * k];
};
function curve(p) {
  const s = p.s, t = p.t;
  if (s === t) { const x = s.x + s.w, y = s.y; p.at = () => [x + 40, y - 24]; return `M${x},${y - 5}C${x + 44},${y - 34} ${x + 44},${y + 34} ${x + 2},${y + 6}`; }
  const sc = [s.x + s.w / 2, s.y], tc = [t.x + t.w / 2, t.y];
  const dx = tc[0] - sc[0], dy = tc[1] - sc[1], len = Math.hypot(dx, dy) || 1;
  const back = MODEL.edges.some(e => e.s === t.id && e.t === s.id), bend = Math.min(90, len * 0.16) * (p.vocab === "schema" ? 1.5 : 1) + (back ? 14 : 0);
  const cx = (sc[0] + tc[0]) / 2 - dy / len * bend, cy = (sc[1] + tc[1]) / 2 + dx / len * bend;
  const a = clip(s, cx, cy), b = clip(t, cx, cy);
  p.at = u => [(1 - u) * (1 - u) * a[0] + 2 * u * (1 - u) * cx + u * u * b[0], (1 - u) * (1 - u) * a[1] + 2 * u * (1 - u) * cy + u * u * b[1]];
  return `M${a[0]},${a[1]}Q${cx},${cy} ${b[0]},${b[1]}`;
}
const edgeSel = d3.select("#edges").selectAll("path").data(pairs, d => d.key).join("path").attr("class", d => "edge " + d.vocab).attr("d", curve).attr("marker-end", d => `url(#a-${d.vocab})`);

const boxSel = d3.select("#boxes").selectAll("g").data(MODEL.classes, d => d.id).join("g").attr("class", d => "box " + (d.own ? "own" : "sch")).attr("tabindex", 0)
  .attr("transform", d => `translate(${d.x},${d.y - d.h / 2})`)
  .on("click", (ev, d) => { ev.stopPropagation(); select(d.id); }).on("keydown", (ev, d) => { if (ev.key === "Enter") select(d.id); });
boxSel.append("rect").attr("width", d => d.w).attr("height", d => d.h);
boxSel.append("text").attr("x", 9).attr("y", d => d.h / 2).text(d => d.text);
boxSel.append("title").text(d => d.note);

let selected = null;
const shown = p => $(p.vocab === "pdr" ? "showPdr" : "showSchema").checked;
function draw() {
  const on = p => selected && (p.s.id === selected || p.t.id === selected);
  const near = new Set(selected ? [selected] : []);
  if (selected) { pairs.filter(p => shown(p) && on(p)).forEach(p => { near.add(p.s.id); near.add(p.t.id); }); const c = byId.get(selected); if (c.parent) near.add(c.parent); MODEL.classes.forEach(x => { if (x.parent === selected) near.add(x.id); }); }
  edgeSel.attr("display", p => shown(p) ? null : "none").classed("on", on).classed("off", p => selected && !on(p));
  boxSel.classed("sel", d => d.id === selected).classed("dim", d => selected && !near.has(d.id));
  const lab = selected ? pairs.filter(p => shown(p) && on(p)) : [];
  d3.select("#labels").selectAll("text").data(lab, d => d.key).join("text").attr("class", d => "elabel " + d.vocab).attr("text-anchor", "middle")
    .each(function (d) { const q = d.at(d.s.id === selected ? 0.74 : 0.26); d3.select(this).attr("x", q[0]).attr("y", q[1] - 3); })   // near the other class, so labels do not pile up on the selected one
    .text(d => { const n = d.props.map(p => p.name.replace(/^(pdr|schema):/, "")); return n.length > 2 ? `${n[0]}, ${n[1]} +${n.length - 2}` : n.join(", "); });
}
const go = id => `<a data-go="${esc(id)}">${esc(byId.get(id).text)}</a>`;
function panel() {
  const p = $("panel");
  if (!selected) {
    const own = MODEL.classes.filter(c => c.own).sort((a, b) => a.text.localeCompare(b.text));
    p.innerHTML = `<h2>The classes</h2><p>Nothing is selected. Click a class in the diagram or in this list.</p>
      <h3>How to read it</h3><ul><li><b>Left to right is general to specific.</b> schema:Thing is the most general class. A line from a class to one on its right means the one on the right is a kind of it.</li>
      <li><b>Blue boxes</b> are classes this project defines. <b>White boxes</b> are schema.org classes the project builds on.</li>
      <li><b>Arrows</b> are properties that point from a record of one class to a record of another. Solid arrows are this project's properties; dashed arrows are schema.org and PROV properties the graphs use.</li>
      <li>A subclass can use everything its superclasses can. An arrow drawn to schema:Thing can point at any class.</li></ul>
      <h3>Classes this project defines (${own.length})</h3><ul>${own.map(c => `<li>${go(c.id)} <span class="muted">kind of ${esc(short(c.parent))}</span></li>`).join("")}</ul>
      <p class="muted" style="font-family:Montserrat,sans-serif;font-size:11.5px">Vocabulary version ${esc(MODEL.version)}, ${esc(MODEL.modified)}.</p>`;
  } else {
    const c = byId.get(selected), up = []; for (let x = c; x.parent; x = byId.get(x.parent)) up.push(x.parent);
    const subs = MODEL.classes.filter(x => x.parent === c.id), out = pairs.filter(x => x.s === c), inn = pairs.filter(x => x.t === c && x.s !== c);
    const list = (rows, other) => rows.length ? "<ul>" + rows.map(r => `<li>${other(r)}: ${r.props.map(q => `<code title="${esc(q.note)}">${esc(q.name)}</code>`).join(", ")}</li>`).join("") + "</ul>" : `<p class="muted">None.</p>`;
    p.innerHTML = `<h2>${esc(c.text)}</h2><div><span class="pill">${c.own ? "Defined by this project" : "schema.org class"}</span>${c.own && c.label ? `<span class="muted">${esc(c.label)}</span>` : ""}</div>
      <p>${esc(c.note)}</p>
      <h3>Superclasses (it is a kind of)</h3>${up.length ? `<p style="font-family:Montserrat,sans-serif;font-size:13px">${up.map(go).join(" → ")}</p>` : `<p class="muted">None. This is the top of the tree.</p>`}
      <h3>Subclasses (kinds of it)</h3>${subs.length ? "<ul>" + subs.map(s => `<li>${go(s.id)}</li>`).join("") + "</ul>" : `<p class="muted">None in this model.</p>`}
      <h3>Points to</h3>${list(out, r => "→ " + go(r.t.id))}
      <h3>Pointed to by</h3>${list(inn, r => "← " + go(r.s.id))}
      <h3>Attributes</h3><p style="font-family:Montserrat,sans-serif;font-size:13px">${c.attributes ? `${c.attributes} project properties hold plain values (text, numbers, dates) on this class.` : "No project property with a plain value is defined directly on this class."} ${c.own ? `<a href="./#${esc(c.id.slice(4))}" style="cursor:pointer">See it in the vocabulary table</a>.` : `<a href="https://schema.org/${esc(c.id.slice(7))}" target="_blank" rel="noopener">schema.org definition</a>.`}</p>`;
  }
  p.querySelectorAll("[data-go]").forEach(a => a.onclick = () => select(a.dataset.go));
  p.scrollTop = 0;
}
function select(id) { selected = id && byId.has(id) ? id : null; draw(); panel(); }
function fit() {
  const b = $("view").getBBox(), r = $("stage").getBoundingClientRect(); if (!b.width || !r.width) return;
  const k = Math.min(1.25, (r.width - 40) / b.width, (r.height - 40) / b.height);
  svg.call(zoom.transform, d3.zoomIdentity.translate((r.width - b.width * k) / 2 - b.x * k, (r.height - b.height * k) / 2 - b.y * k).scale(k));
}
$("showPdr").onchange = $("showSchema").onchange = draw;
$("reset").onclick = () => select(null);
$("zin").onclick = () => svg.transition().duration(150).call(zoom.scaleBy, 1.3); $("zout").onclick = () => svg.transition().duration(150).call(zoom.scaleBy, 1 / 1.3); $("zfit").onclick = fit;
addEventListener("resize", fit);
select(location.hash ? decodeURIComponent(location.hash.slice(1)) : null); fit();
</script>
</body></html>
"""

if __name__ == "__main__":
    m = build()
    print(f"wrote ontology/diagram.html: {len(m['classes'])} classes, {sum(len(e['props']) for e in m['edges'])} connecting properties between {len(m['edges'])} pairs of classes")
