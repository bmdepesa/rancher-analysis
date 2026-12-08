#!/usr/bin/env python3
"""Build rancher-analysis outputs. Usage: build.py <projects-root> <out-dir>"""
import os, sys, re, json, glob, math, collections
sys.path.insert(0, os.path.dirname(__file__))
from catalog import CATEGORIES, FEATURES

ROOT, OUT = sys.argv[1], sys.argv[2]
BE = os.path.join(ROOT, "rancher", "rancher")
UI = os.path.join(ROOT, "rancher", "dashboard")
CY = os.path.join(UI, "cypress/e2e/tests")
TA = os.path.join(ROOT, "rancher", "test-analysis")

tests = json.load(open(os.path.join(TA, "tests-classification.json")))
area = {a["id"]: a for a in tests["areas"]}
srcpk = json.load(open(os.path.join(TA, "source-classification.json")))["packages"]


def has_glob(p):
    return any(c in p for c in "*?[")


def exists(base, p):
    return bool(glob.glob(os.path.join(base, p))) if has_glob(p) else os.path.exists(os.path.join(base, p))


cats = {c[0]: c for c in CATEGORIES}
ids = {f["id"] for f in FEATURES}
problems = []
for f in FEATURES:
    for k in ("flags", "be", "ui", "cy", "bt", "deps"):
        f.setdefault(k, [])
    if f["cat"] not in cats:
        problems.append(f"{f['id']}: bad cat")
    for dd in f["deps"]:
        if dd not in ids:
            problems.append(f"{f['id']}: unknown dep {dd}")
    for b in f["bt"]:
        if b not in area:
            problems.append(f"{f['id']}: unknown test area {b}")
    f["be_missing"] = [p for p in f["be"] if not exists(BE, p)]
    f["ui_missing"] = [p for p in f["ui"] if not exists(UI, p)]
    f["cy_files"] = sorted({os.path.relpath(x, CY) for g in f["cy"] for x in glob.glob(os.path.join(CY, g), recursive=True)})
    f["cy_unmatched"] = [g for g in f["cy"] if not glob.glob(os.path.join(CY, g), recursive=True)]
    f["bt_files"] = sum(area[b]["file_count"] for b in f["bt"] if b in area)
    f["bt_funcs"] = sum(area[b]["test_function_count"] for b in f["bt"] if b in area)
    f["has_be"] = bool(f["be"])
    f["has_ui"] = bool(f["ui"])
    be_cov, ui_cov = f["bt_funcs"] > 0, len(f["cy_files"]) > 0
    f["coverage"] = "both" if be_cov and ui_cov else "backend-e2e-only" if be_cov else "ui-e2e-only" if ui_cov else "none"
for f in FEATURES:
    for k in ("be_missing", "ui_missing", "cy_unmatched"):
        for p in f[k]:
            problems.append(f"{f['id']}: {k} {p}")
print("PROBLEMS:", len(problems))
print("\n".join(problems[:80]))

# ---- unmapped surface (completeness check) ----
be_refs = [p.rstrip("/") for f in FEATURES for p in f["be"]]


def under(a, b):  # a equals/under b
    return a == b or a.startswith(b + "/")


unm_be = [p["package"] for p in srcpk
          if p["package"].startswith(("pkg/", "cmd/")) and not p["package"].startswith(("pkg/generated", "pkg/plan/generated", "pkg/client"))
          and not any(under(p["package"], r) or under(r, p["package"]) for r in be_refs)]
ui_ref_abs = set()
for f in FEATURES:
    for p in f["ui"]:
        for x in (glob.glob(os.path.join(UI, p)) if has_glob(p) else [os.path.join(UI, p)]):
            ui_ref_abs.add(os.path.relpath(x, UI))
ui_surface = []
for dd in ["shell/edit", "shell/list", "shell/detail", "shell/cloud-credential", "shell/machine-config", "shell/pages/c/_cluster", "shell/chart", "shell/pages", "pkg"]:
    for e in sorted(os.listdir(os.path.join(UI, dd))):
        rel = f"{dd}/{e}"
        if e in ("__tests__", "__test__") or e.startswith("."):
            continue
        base = re.sub(r"\.(vue|js|ts)$", "", rel)
        if any(under(r, rel) or under(rel, r) or r.startswith(base + ".") for r in ui_ref_abs):
            continue
        ui_surface.append(rel)
print("unmapped backend pkgs:", len(unm_be), "unmapped UI entries:", len(ui_surface))


from xml.sax.saxutils import escape as esc


def collapse(lst, depth):
    c = collections.Counter("/".join(x.split("/")[:depth]) for x in lst)
    return dict(sorted(c.items()))


# ---- JSON ----
out_json = dict(
    categories=[dict(id=c[0], name=c[1], description=c[2], features=[f["id"] for f in FEATURES if f["cat"] == c[0]]) for c in CATEGORIES],
    feature_flags_source="rancher/pkg/features/feature.go",
    path_roots=dict(be="rancher/rancher/", ui="rancher/dashboard/", cypress="rancher/dashboard/cypress/e2e/tests/"),
    features=[{k: f[k] for k in ("id", "name", "cat", "desc", "flags", "deps", "be", "ui", "cy_files", "bt", "bt_files", "bt_funcs", "coverage", "be_missing", "ui_missing")} for f in FEATURES],
    unmapped_backend_packages=unm_be, unmapped_ui_entries=ui_surface)
json.dump(out_json, open(os.path.join(OUT, "feature-catalog.json"), "w"), indent=1)


def code(lst, n=None):
    lst = lst or []
    s = "<br>".join(f"`{x}`" for x in (lst[:n] if n else lst))
    if n and len(lst) > n:
        s += f"<br>…+{len(lst)-n} more"
    return s or "—"


COV_LABEL = {"both": "Backend e2e + UI e2e", "backend-e2e-only": "Backend e2e only", "ui-e2e-only": "UI e2e (Cypress) only", "none": "**No e2e found**"}


def slug(s):
    return re.sub(r"[^a-z0-9 -]+", "", s.lower()).strip().replace(" ", "-")


tot = collections.Counter(f["coverage"] for f in FEATURES)
fl = collections.defaultdict(list)
for f in FEATURES:
    for x in f["flags"]:
        fl[x].append(f["id"])
fname = {f["id"]: f["name"] for f in FEATURES}

m = ["# Rancher Manager — Feature Catalog", "",
     "Feature inventory for the Rancher Manager server (`rancher/`, Go) and its UI (`dashboard/`, Vue). Features are grouped by category. For each one the catalog lists the backend and UI code locations and the e2e tests that exist today. Use it as the checklist for test coverage.", "",
     "Paths are relative to `rancher/` (backend) and `dashboard/` (UI). Cypress specs are relative to `dashboard/cypress/e2e/tests/`. "
     "Backend test areas refer to `../test-analysis/tests-classification.md`. Relationship diagrams are in [`diagrams.md`](diagrams.md).", "",
     f"**{len(FEATURES)} features in {len(CATEGORIES)} categories.** {sum(1 for f in FEATURES if f['flags'])} are gated by one or more backend feature flags ({len(fl)} distinct flags referenced).", "",
     "## Coverage summary", "", "| Coverage | Features |", "|---|---|"] + \
    [f"| {COV_LABEL[k]} | {tot.get(k, 0)} |" for k in ("both", "backend-e2e-only", "ui-e2e-only", "none")] + \
    ["", "![coverage by category](coverage-by-category.svg)", "",
     "Coverage here means that an e2e test *exercises the area*. It does not mean all behaviour is asserted; see `../test-analysis/` for strength levels. "
     "Links from features to tests were made by hand and are a first pass, so verify before relying on a \"covered\" rating.", "",
     "## Contents", ""]
for cid, cname, cdesc in CATEGORIES:
    m.append(f"- [{cname}](#{slug(cname)}) — {len([f for f in FEATURES if f['cat'] == cid])} features")
m += ["- [Backend feature flags](#backend-feature-flags)", "- [Gaps](#gaps-features-without-e2e-coverage)", "- [Appendix: code not mapped to any feature](#appendix-code-not-mapped-to-any-feature)", ""]
for cid, cname, cdesc in CATEGORIES:
    fs = [f for f in FEATURES if f["cat"] == cid]
    m += [f"## {cname}", "", cdesc, "",
          "| Feature | Backend code (`rancher/`) | UI code (`dashboard/`) | Backend e2e (areas) | UI e2e (Cypress) | Flags |", "|---|---|---|---|---|---|"]
    for f in fs:
        bt = "<br>".join(f"`{b}` ({area[b]['test_function_count']} tests)" for b in f["bt"]) or "—"
        if f["cy_files"]:
            cy = f"{len(f['cy_files'])} specs<br>" + "<br>".join(f"`{x}`" for x in f["cy_files"][:4]) + (f"<br>…+{len(f['cy_files'])-4} more" if len(f["cy_files"]) > 4 else "")
        else:
            cy = "—"
        m.append(f"| **{f['name']}** (`{f['id']}`)<br>{f['desc']} | {code(f['be'], 6)} | {code(f['ui'], 6)} | {bt} | {cy} | {code(f['flags'])} |")
    m.append("")
    dl = [f for f in fs if f["deps"]]
    if dl:
        m.append("Depends on: " + "; ".join(f"`{f['id']}` → " + ", ".join(f"`{x}`" for x in f["deps"]) for f in dl) + "\n")

m += ["## Backend feature flags", "", "Defined in `rancher/pkg/features/feature.go`. The UI reads them through `shell/store/features.js` and `shell/config/features.js`.", "",
      "| Flag | Features gated |", "|---|---|"]
for k in sorted(fl):
    m.append(f"| `{k}` | {', '.join('`' + x + '`' for x in fl[k])} |")
m += ["", "Flags in `feature.go` that gate behaviour inside a feature rather than a whole feature, so they are not listed above: "
      "`unsupported-storage-drivers`, `multi-cluster-management`, `consistent-hashing-cluster-ownership`, `crt-token-ttl-rotation`, `ui-configurable-tables`.", ""]
gaps = [f for f in FEATURES if f["coverage"] == "none"]
m += ["## Gaps: features without e2e coverage", "",
      "No backend e2e test area and no Cypress spec is linked to these features. Some may be covered by unit tests or by tests I did not link, so confirm each one.", "",
      "| Feature | Category | Backend code | UI code |", "|---|---|---|---|"]
for f in gaps:
    m.append(f"| `{f['id']}` {f['name']} | {cats[f['cat']][1]} | {'yes' if f['has_be'] else '—'} | {'yes' if f['has_ui'] else '—'} |")
m += ["", "### Covered at one layer only", "", "| Feature | Covered by | Missing |", "|---|---|---|"]
for f in FEATURES:
    if f["coverage"] == "backend-e2e-only" and f["has_ui"]:
        m.append(f"| `{f['id']}` {f['name']} | backend e2e | Cypress spec |")
    if f["coverage"] == "ui-e2e-only" and f["has_be"]:
        m.append(f"| `{f['id']}` {f['name']} | Cypress | backend e2e |")
m += ["", "## Appendix: code not mapped to any feature", "",
      "Completeness check: backend packages and UI entries that no feature above references. Most are shared infrastructure, generated code or types.", "",
      f"### Backend packages ({len(unm_be)}), grouped by prefix", "", "| Prefix | Packages |", "|---|---|"] + \
    [f"| `{k}` | {v} |" for k, v in collapse(unm_be, 3).items()] + \
    ["", f"### UI entries ({len(ui_surface)})", "", ", ".join(f"`{x}`" for x in ui_surface), ""]
open(os.path.join(OUT, "feature-catalog.md"), "w").write("\n".join(m))


# ---- mermaid ----
def mid(x):
    return re.sub(r"\W", "_", x)


fcat = {f["id"]: f["cat"] for f in FEATURES}
edges = collections.Counter()
for f in FEATURES:
    for dep in f["deps"]:
        if fcat[dep] != f["cat"]:
            edges[(f["cat"], fcat[dep])] += 1

d = ["# Feature relationship diagrams", "",
     "Mermaid diagrams (render on GitHub, GitLab and most IDEs). Standalone SVGs: [`coverage-by-category.svg`](coverage-by-category.svg), [`category-map.svg`](category-map.svg).", "",
     "![category map](category-map.svg)", "",
     "## 1. System architecture (layers)", "", "```mermaid", "flowchart TB",
     '  subgraph UI["dashboard/ (Vue UI + extensions)"]', '    shell["shell/: pages, edit/list/detail, models, store"]',
     '    pkgs["pkg/: aks, eks, gke, imported, harvester-manager, cert-manager, rancher-prime, kubectl-explain"]', '    ext["UI extensions (installed from catalog)"]', "  end",
     '  subgraph API["rancher/ API layer"]', '    steve["Steve /v1 (pkg/api/steve)"]', '    norman["Norman /v3 + v3-public (pkg/api/norman)"]',
     '    extapi["ext.cattle.io (pkg/ext)"]', '    authn["Auth (pkg/auth, pkg/oidc)"]', '    proxy["Proxies: k8s, meta, tunnel"]', "  end",
     '  subgraph CTL["rancher/ controllers (pkg/controllers)"]', '    mgmt["management: auth, cluster, drivers, hosted"]', '    prov["capr + provisioningv2 + operations"]',
     '    dash["dashboard: charts, fleet, plugins"]', '    down["managementuser / managementagent (downstream)"]', "  end",
     '  subgraph DS["Downstream clusters"]', '    agent["cattle-cluster-agent / system-agent"]', '    k8s["RKE2 / K3s / hosted / imported"]', "  end",
     "  shell --> steve", "  shell --> norman", "  shell --> extapi", "  pkgs --> steve", "  ext --> shell", "  steve --> authn", "  norman --> authn", "  extapi --> authn",
     "  steve --> mgmt", "  steve --> prov", "  steve --> dash", "  mgmt --> proxy", "  prov --> proxy", "  proxy -. tunnel .-> agent", "  agent --> down", "  down --> k8s", "  prov --> k8s", "```", ""]
d += ["## 2. Category dependency map", "",
      "An edge means a feature in the source category depends on a feature in the target category. It is aggregated from each feature's `deps`; the number is the count of dependencies.", "",
      "```mermaid", "flowchart LR"]
for cid, cname, _ in CATEGORIES:
    d.append(f'  {cid}["{cname}"]')
for (a, b), n_ in sorted(edges.items()):
    d.append(f"  {a} -->|{n_}| {b}")
d += ["```", ""]
n = 3
for cid, cname, cdesc in CATEGORIES:
    fs = [f for f in FEATURES if f["cat"] == cid]
    d += [f"## {n}. {cname}", "", f"{cdesc} Colour shows e2e coverage: green = backend and UI, blue = backend only, orange = UI only, red = none. Rounded grey nodes belong to another category.", "",
          "```mermaid", "flowchart LR"]
    ext_nodes = set()
    for f in fs:
        d.append(f'  {mid(f["id"])}["{f["name"]}"]')
        for dep in f["deps"]:
            if fcat[dep] != cid:
                ext_nodes.add(dep)
    for e in sorted(ext_nodes):
        d.append(f'  {mid(e)}(["{fname[e]}"])')
    for f in fs:
        for dep in f["deps"]:
            d.append(f"  {mid(f['id'])} --> {mid(dep)}")
    d += ["  classDef both fill:#c8e6c9,stroke:#2e7d32;", "  classDef be fill:#bbdefb,stroke:#1565c0;", "  classDef ui fill:#ffe0b2,stroke:#ef6c00;",
          "  classDef none fill:#ffcdd2,stroke:#c62828;", "  classDef ext fill:#f5f5f5,stroke:#9e9e9e,stroke-dasharray:4 3;"]
    cls = {"both": "both", "backend-e2e-only": "be", "ui-e2e-only": "ui", "none": "none"}
    for f in fs:
        d.append(f"  class {mid(f['id'])} {cls[f['coverage']]};")
    for e in sorted(ext_nodes):
        d.append(f"  class {mid(e)} ext;")
    d += ["```", ""]
    n += 1
d += [f"## {n}. Feature flags → features", "", "```mermaid", "flowchart LR"]
for k in sorted(fl):
    d.append(f'  FL_{mid(k)}{{{{"{k}"}}}}')
    for x in fl[k]:
        d.append(f'  FL_{mid(k)} --> {mid(x)}["{fname[x]}"]')
d += ["```", ""]
n += 1
d += [f"## {n}. Core request flows", "", "### Login and API access", "", "```mermaid", "sequenceDiagram",
      "  participant B as Browser (dashboard)", "  participant R as Rancher (auth + steve/norman)", "  participant P as Auth provider (LDAP/SAML/OIDC/OAuth)",
      "  B->>R: GET /v3-public/authProviders", "  B->>R: POST login (local) or redirect to IdP", "  R->>P: authenticate, fetch principals/groups", "  P-->>R: identity",
      "  R-->>B: session token (v3 token / ext token)", "  B->>R: /v1 (steve) and /v3 (norman) with token", "  R->>R: RBAC (GlobalRole, RTB, impersonation)", "```", "",
      "### Provision a downstream cluster", "", "```mermaid", "sequenceDiagram",
      "  participant U as User (UI)", "  participant R as Rancher controllers", "  participant M as Machine or host (node driver, custom)", "  participant A as system-agent / cluster-agent",
      "  U->>R: create provisioning.cattle.io Cluster (+ cloud credential)", "  R->>M: machine provisioning (rke-machine) or join command",
      "  M->>R: bootstrap / plan secret request", "  R->>A: plans (install RKE2/K3s, etc.)", "  A-->>R: plan applied, node registered",
      "  R->>R: cluster agent, fleet and RBAC deployed, status Active", "```", ""]
open(os.path.join(OUT, "diagrams.md"), "w").write("\n".join(d))

# ---- SVG 1: coverage by category ----
COL = {"both": "#66bb6a", "backend-e2e-only": "#42a5f5", "ui-e2e-only": "#ffa726", "none": "#ef5350"}
W, rowh, left = 980, 34, 330
H = 90 + rowh * len(CATEGORIES) + 20
s = [f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" font-family="Helvetica,Arial,sans-serif" font-size="13">',
     f'<rect width="{W}" height="{H}" fill="white"/>', '<text x="20" y="28" font-size="17" font-weight="bold">E2E coverage of features by category</text>']
lx = 20
for k, lab in (("both", "Backend + UI e2e"), ("backend-e2e-only", "Backend e2e only"), ("ui-e2e-only", "UI e2e only"), ("none", "None")):
    s.append(f'<rect x="{lx}" y="42" width="14" height="14" fill="{COL[k]}"/><text x="{lx+20}" y="54">{lab}</text>')
    lx += 170
maxn = max(len([f for f in FEATURES if f["cat"] == c[0]]) for c in CATEGORIES)
unit = (W - left - 60) / maxn
for i, (cid, cname, _) in enumerate(CATEGORIES):
    y = 80 + i * rowh
    s.append(f'<text x="{left-10}" y="{y+17}" text-anchor="end">{esc(cname[:44])}</text>')
    x = left
    for k in ("both", "backend-e2e-only", "ui-e2e-only", "none"):
        c = len([f for f in FEATURES if f["cat"] == cid and f["coverage"] == k])
        if c:
            s.append(f'<rect x="{x:.0f}" y="{y}" width="{c*unit-2:.0f}" height="24" fill="{COL[k]}"/><text x="{x+c*unit/2-1:.0f}" y="{y+17}" text-anchor="middle" fill="white" font-weight="bold">{c}</text>')
            x += c * unit
s.append("</svg>")
open(os.path.join(OUT, "coverage-by-category.svg"), "w").write("\n".join(s))

# ---- SVG 2: category map ----
R, cx, cy_ = 300, 450, 420
pos = {}
for i, (cid, cname, _) in enumerate(CATEGORIES):
    a = 2 * math.pi * i / len(CATEGORIES) - math.pi / 2
    pos[cid] = (cx + R * math.cos(a), cy_ + R * math.sin(a))
s = ['<svg xmlns="http://www.w3.org/2000/svg" width="900" height="830" font-family="Helvetica,Arial,sans-serif" font-size="12">', '<rect width="900" height="830" fill="white"/>',
     '<defs><marker id="a" markerWidth="8" markerHeight="8" refX="7" refY="4" orient="auto"><path d="M0,0 L8,4 L0,8 z" fill="#78909c"/></marker></defs>',
     '<text x="20" y="28" font-size="17" font-weight="bold">Category dependency map</text>',
     '<text x="20" y="46" fill="#555">Arrow: source category depends on target category (label = number of feature dependencies). Fill: green = all features have e2e, yellow = at least half, red = fewer.</text>']
for (a, b), c in edges.items():
    (x1, y1), (x2, y2) = pos[a], pos[b]
    dx, dy = x2 - x1, y2 - y1
    L = math.hypot(dx, dy) or 1
    sx, sy, ex, ey = x1 + dx / L * 55, y1 + dy / L * 32, x2 - dx / L * 60, y2 - dy / L * 36
    mx, my = (sx + ex) / 2 - dy / L * 20, (sy + ey) / 2 + dx / L * 20
    s.append(f'<path d="M{sx:.0f},{sy:.0f} Q{mx:.0f},{my:.0f} {ex:.0f},{ey:.0f}" fill="none" stroke="#78909c" stroke-width="{1+min(c,6)*0.5}" opacity="0.7" marker-end="url(#a)"/>')
    s.append(f'<text x="{mx:.0f}" y="{my:.0f}" fill="#37474f" font-size="10">{c}</text>')
for cid, cname, _ in CATEGORIES:
    x, y = pos[cid]
    fs = [f for f in FEATURES if f["cat"] == cid]
    cov = len([f for f in fs if f["coverage"] != "none"])
    col = "#c8e6c9" if cov == len(fs) else "#fff9c4" if cov >= len(fs) / 2 else "#ffcdd2"
    s.append(f'<rect x="{x-62:.0f}" y="{y-30:.0f}" width="124" height="60" rx="8" fill="{col}" stroke="#455a64"/>')
    l1, l2 = "", ""
    for w in cname.split(" "):
        if len(l1) + len(w) < 17 and not l2:
            l1 += w + " "
        else:
            l2 += w + " "
    s.append(f'<text x="{x:.0f}" y="{y-8:.0f}" text-anchor="middle" font-weight="bold">{esc(l1.strip())}</text><text x="{x:.0f}" y="{y+6:.0f}" text-anchor="middle" font-weight="bold">{esc(l2.strip()[:20])}</text>')
    s.append(f'<text x="{x:.0f}" y="{y+22:.0f}" text-anchor="middle" fill="#444">{len(fs)} features · {cov} w/ e2e</text>')
s.append("</svg>")
open(os.path.join(OUT, "category-map.svg"), "w").write("\n".join(s))
print(dict(tot))
