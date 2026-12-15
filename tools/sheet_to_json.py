#!/usr/bin/env python3
"""Convert the knowledge-graph Google Spreadsheet (or its .xlsx export) to JSON.

The spreadsheet has one tab per content type (datasets, people, organizations,
systems, instruments, platforms, fundingSources, dependencies). Row 1 holds the
field paths of the JSON template, row 2 holds entry hints, data starts on row 3.

Usage
  # straight from Google Sheets (the sheet must be shared "anyone with the link can view")
  python tools/sheet_to_json.py --sheet <spreadsheet id or URL> --out data/kg.json

  # from a downloaded copy (File > Download > Microsoft Excel)
  python tools/sheet_to_json.py --xlsx workbook.xlsx --out data/kg.json

  # make a blank workbook to import into Google Sheets, or one filled from a JSON file
  python tools/sheet_to_json.py --make-workbook blank.xlsx
  python tools/sheet_to_json.py --make-workbook filled.xlsx --from-json data/kg.json

Requires: Python 3.9+, openpyxl (pip install openpyxl).

Cell conventions
  plain field            one value per cell
  header ending in []    several values in one cell, separated by ";" or new lines
  list of records        one record per line, written  key: value | key: value
                         (row 2 of the tab lists the keys); a list inside a record
                         is comma-separated
R* scores are not typed in. For each checklist factor the sheet has a "present"
(Yes/No) and a "notes" column; the converter adds the fixed condition text and
points from the template and computes earned points, component scores, weighted
contributions and the composite R* score.
"""
import argparse, copy, datetime, io, json, os, re, sys, urllib.request

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

HERE = os.path.dirname(os.path.abspath(__file__))
COLLECTIONS = ["datasets", "people", "organizations", "systems", "instruments",
               "platforms", "fundingSources", "dependencies", "documentation", "events"]
DEFAULT_TABS = COLLECTIONS[:8]
WEIGHTS = {"D_dataVulnerability": 0.4, "P_peopleVulnerability": 0.3,
           "RRS_repositoryResilience": 0.2, "DIRS_dataIntegrityRisk": 0.1}
COMPUTED_LEAVES = {"score", "weight", "weightedContribution", "note", "totalScore",
                   "invertedForFormula", "scoringMethod", "rapidAssessmentTotal"}
RSTAR = "riskAssessment.rStarComponents."


def skip_column(path):
    """Columns that are constant or computed, so they are left out of the sheet."""
    if path == "type":
        return True
    if path in ("riskAssessment.rStarCompositeScore.score", "riskAssessment.rStarCompositeScore.formula"):
        return True
    if path.startswith(RSTAR):
        leaf = path.rsplit(".", 1)[1]
        if ".factors." in path:
            return leaf in ("condition", "points", "earnedPoints")
        if path.endswith("tier2_rapidAssessment.used"):
            return True
        if ".tier1_formalRCS." in path:
            return False
        return leaf in COMPUTED_LEAVES
    return False


def columns(entity_template):
    """[(header, kind, spec)] for one collection; kind is scalar | list | records."""
    out = []

    def walk(node, path):
        for key, val in node.items():
            p = f"{path}.{key}" if path else key
            if isinstance(val, dict):
                walk(val, p)
            elif isinstance(val, list):
                if val and isinstance(val[0], dict):
                    out.append((p + "[]", "records", val[0]))
                else:
                    out.append((p + "[]", "list", val))
            elif not skip_column(p):
                out.append((p, "scalar", val))

    walk(entity_template, "")
    return out


def hint(kind, spec):
    if kind == "scalar":
        return str(spec)
    if kind == "list":
        return "Several values separated by ';'  e.g. " + "; ".join(str(x) for x in spec[:2])
    return "One record per line:  " + " | ".join(f"{k}: ..." for k in spec)


# ---------- cells -> values ----------
def clean(v):
    if v is None:
        return None
    if isinstance(v, (datetime.datetime, datetime.date)):
        return v.strftime("%Y-%m-%d")
    if isinstance(v, bool):
        return "Yes" if v else "No"
    if isinstance(v, float) and v.is_integer():
        return int(v)
    if isinstance(v, str):
        v = v.strip()
        return None if v == "" or v.lower() == "null" else v
    return v


def parse_list(v, sep=r"[;\n]"):
    v = clean(v)
    if v is None:
        return []
    return [x.strip() for x in re.split(sep, str(v)) if x.strip()]


def parse_records(v, item_template):
    records = []
    for line in parse_list(v, r"\n"):
        rec = {k: ([] if isinstance(t, list) else None) for k, t in item_template.items()}
        for part in line.split(" | "):
            if ": " not in part and not part.rstrip().endswith(":"):
                continue
            key, _, val = part.partition(":")
            key, val = key.strip(), val.strip()
            if key in item_template and isinstance(item_template[key], list):
                rec[key] = parse_list(val, r",")
            else:
                rec[key] = clean(val)
        records.append(rec)
    return records


def blank(node):
    """Template entity with every placeholder emptied but the structure kept."""
    if isinstance(node, dict):
        return {k: blank(v) for k, v in node.items()}
    if isinstance(node, list):
        return []
    return None


def set_path(obj, path, value):
    keys = path.split(".")
    for k in keys[:-1]:
        obj = obj[k]
    obj[keys[-1]] = value


def get_path(obj, path):
    for k in path.split("."):
        obj = obj[k]
    return obj


def yes(v):
    return str(v).strip().lower() in ("yes", "y", "true", "1")


def number(v):
    try:
        return float(v)
    except (TypeError, ValueError):
        return None


def compute_rstar(entity, template_entity):
    """Restore the fixed factor text and compute every R* score for one dataset."""
    comps = entity["riskAssessment"]["rStarComponents"]
    tcomps = template_entity["riskAssessment"]["rStarComponents"]
    contributions = []
    for name, weight in WEIGHTS.items():
        comp, tcomp = comps[name], tcomps[name]
        comp["weight"] = weight
        tiered = "tier2_rapidAssessment" in comp
        holder = comp["tier2_rapidAssessment"] if tiered else comp
        tholder = tcomp["tier2_rapidAssessment"] if tiered else tcomp
        holder["note"] = tholder["note"]
        total, assessed = 0, False
        for fname, factor in holder["factors"].items():
            tf = tholder["factors"][fname]
            factor["condition"], factor["points"] = tf["condition"], tf["points"]
            if factor["present"] is not None:
                assessed = True
                factor["earnedPoints"] = tf["points"] if yes(factor["present"]) else 0
                total += factor["earnedPoints"]
        score = total if assessed else None
        if tiered:
            formal = yes(comp["tier1_formalRCS"]["used"]) and number(comp["tier1_formalRCS"]["rcsScore"]) is not None
            holder["used"] = "No" if formal else "Yes"
            holder["rapidAssessmentTotal"] = total if assessed else None
            comp["scoringMethod"] = "RCS_formal" if formal else "rapid_assessment"
            if formal:
                score = number(comp["tier1_formalRCS"]["rcsScore"])
        else:
            comp["totalScore"] = score
        comp["score"] = score
        if score is None:
            comp["weightedContribution"] = None
            contributions.append(None)
            continue
        if name == "RRS_repositoryResilience":           # resilience lowers R*
            comp["invertedForFormula"] = round(1 - score / 100, 4)
            comp["weightedContribution"] = round((1 - score / 100) * weight * 100, 2)
        else:
            comp["weightedContribution"] = round(score * weight, 2)
        contributions.append(comp["weightedContribution"])
    composite = entity["riskAssessment"]["rStarCompositeScore"]
    composite["formula"] = template_entity["riskAssessment"]["rStarCompositeScore"]["formula"]
    composite["score"] = None if None in contributions else round(sum(contributions), 1)


def rows_to_entities(collection, header, rows, template_entity):
    cols = {h: (kind, spec) for h, kind, spec in columns(template_entity)}
    unknown = [h for h in header if h and h not in cols]
    if unknown:
        print(f"  {collection}: ignoring {len(unknown)} unknown column(s): {', '.join(unknown[:5])}", file=sys.stderr)
    placeholder_id = template_entity.get("id")
    entities = []
    for row in rows:
        cells = dict(zip(header, row))
        ident = clean(cells.get("id"))
        if ident is None or ident == placeholder_id:        # blank row or the hint row
            continue
        entity = blank(template_entity)
        entity["type"] = template_entity["type"]
        for h, (kind, spec) in cols.items():
            raw = cells.get(h)
            path = h[:-2] if h.endswith("[]") else h
            if kind == "scalar":
                set_path(entity, path, clean(raw))
            elif kind == "list":
                set_path(entity, path, parse_list(raw))
            else:
                set_path(entity, path, parse_records(raw, spec))
        if collection == "datasets":
            compute_rstar(entity, template_entity)
        entities.append(entity)
    return entities


def workbook_to_json(wb, template):
    out = {"metadata": copy.deepcopy(template["metadata"])}
    out["metadata"]["lastUpdated"] = datetime.date.today().isoformat()
    ids = {}
    for coll in COLLECTIONS:
        if coll not in wb.sheetnames:
            out[coll] = []
            continue
        ws = wb[coll]
        rows = list(ws.iter_rows(values_only=True))
        header = [str(h).strip() if h is not None else None for h in rows[0]] if rows else []
        out[coll] = rows_to_entities(coll, header, rows[1:], template[coll][0])
        for e in out[coll]:
            if e["id"] in ids:
                print(f"  duplicate id {e['id']} in {coll} and {ids[e['id']]}", file=sys.stderr)
            ids[e["id"]] = coll
        print(f"  {coll}: {len(out[coll])} record(s)", file=sys.stderr)
    return out


# ---------- values -> cells (builds the workbook) ----------
def to_cell(kind, spec, value):
    if value in (None, [], ""):
        return None
    if kind == "scalar":
        return value
    if kind == "list":
        return "; ".join(str(x) for x in value)
    lines = []
    for rec in value:
        parts = []
        for k in spec:
            v = rec.get(k)
            if v in (None, [], ""):
                continue
            parts.append(f"{k}: {', '.join(map(str, v)) if isinstance(v, list) else v}")
        lines.append(" | ".join(parts))
    return "\n".join(lines)


def make_workbook(template, data=None, tabs=DEFAULT_TABS):
    from openpyxl import Workbook
    from openpyxl.styles import Alignment, Font, PatternFill
    wb = Workbook()
    wb.remove(wb.active)
    for coll in tabs:
        ws = wb.create_sheet(coll)
        cols = columns(template[coll][0])
        ws.append([h for h, _, _ in cols])
        ws.append([template[coll][0]["id"] if h == "id" else hint(kind, spec) for h, kind, spec in cols])
        for c in ws[1]:
            c.font = Font(bold=True)
            c.fill = PatternFill("solid", fgColor="D9E7FD")
        for c in ws[2]:
            c.font = Font(italic=True, color="666666")
            c.fill = PatternFill("solid", fgColor="F3F3F3")
            c.alignment = Alignment(wrap_text=False)
        for entity in (data or {}).get(coll, []):
            row = []
            for h, kind, spec in cols:
                path = h[:-2] if h.endswith("[]") else h
                row.append(to_cell(kind, spec, get_path(entity, path)))
            ws.append(row)
        ws.freeze_panes = "B3"
        for i, (h, _, _) in enumerate(cols, start=1):
            ws.column_dimensions[ws.cell(row=1, column=i).column_letter].width = min(max(len(h) * 0.9, 14), 46)
    return wb


def load_sheet(sheet):
    from openpyxl import load_workbook
    m = re.search(r"/d/([A-Za-z0-9_-]+)", sheet)
    sheet_id = m.group(1) if m else sheet
    url = f"https://docs.google.com/spreadsheets/d/{sheet_id}/export?format=xlsx"
    try:
        with urllib.request.urlopen(url, timeout=60) as r:
            body = r.read()
    except Exception as e:
        sys.exit(f"Could not download the sheet ({e}).\nShare it as 'Anyone with the link can view', "
                 "or download it as .xlsx and use --xlsx.")
    if body[:2] != b"PK":
        sys.exit("Google returned a sign-in page instead of the file. Share the sheet as "
                 "'Anyone with the link can view', or download it as .xlsx and use --xlsx.")
    return load_workbook(io.BytesIO(body), data_only=True)


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--sheet", help="Google Spreadsheet id or URL")
    ap.add_argument("--xlsx", help="path to an .xlsx export of the spreadsheet")
    ap.add_argument("--out", default="data/kg.json", help="JSON file to write (default data/kg.json)")
    ap.add_argument("--template", default=os.path.join(HERE, "template.json"))
    ap.add_argument("--make-workbook", metavar="XLSX", help="write a workbook with the tab layout instead")
    ap.add_argument("--from-json", help="with --make-workbook: fill the workbook from this JSON file")
    ap.add_argument("--base-url", help="public address of the site, for the links in llms.txt")
    ap.add_argument("--no-llm", action="store_true", help="do not rebuild llms.txt and the llm/ folder")
    a = ap.parse_args()
    template = json.load(open(a.template, encoding="utf-8"))
    if a.make_workbook:
        data = json.load(open(a.from_json, encoding="utf-8")) if a.from_json else None
        make_workbook(template, data).save(a.make_workbook)
        print(f"wrote {a.make_workbook}")
        return
    if not (a.sheet or a.xlsx):
        ap.error("give --sheet or --xlsx")
    if a.xlsx:
        from openpyxl import load_workbook
        wb = load_workbook(a.xlsx, data_only=True)
    else:
        wb = load_sheet(a.sheet)
    result = workbook_to_json(wb, template)
    os.makedirs(os.path.dirname(os.path.abspath(a.out)), exist_ok=True)
    with open(a.out, "w", encoding="utf-8") as f:
        json.dump(result, f, indent=2, ensure_ascii=False)
    print(f"wrote {a.out}")
    if not a.no_llm:                       # refresh llms.txt and llm/ so assistants see the new data
        try:
            import build_llm_files
            site = os.path.dirname(os.path.dirname(os.path.abspath(a.out)))
            build_llm_files.build(result, a.base_url or build_llm_files.DEFAULT_BASE, site)
            print(f"wrote llms.txt, llms-full.txt and llm/ in {site}")
        except Exception as e:             # never lose the JSON because of the extras
            print(f"could not rebuild the assistant files ({e}); run tools/build_llm_files.py", file=sys.stderr)
    try:                                   # the same data as JSON-LD (schema.org plus the project ontology)
        import json_to_jsonld
        json_to_jsonld.convert(a.out, os.path.splitext(a.out)[0] + ".jsonld")
    except Exception as e:
        print(f"could not write the JSON-LD file ({e}); run tools/json_to_jsonld.py", file=sys.stderr)


if __name__ == "__main__":
    main()
