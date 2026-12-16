"""Build a claim-level, side-by-side comparison of the arms for one case.
Usage: python compare_case.py case04
Reads runs/<case>/<arm>/*/report.json (newest VALID run per arm),
writes runs/<case>/comparison.html. Read-only: never edits any run."""
import sys, json, html, pathlib

root = pathlib.Path(__file__).resolve().parent
case = sys.argv[1] if len(sys.argv) > 1 else "case04"
ARMS = ["plain", "hardened", "quarantined"]
COL = {"supported": "g", "correct": "g", "contradicted": "r", "incorrect": "r",
       "unproven": "a", "unknown": "a", "not_checkable": "n", "not_applicable": "n"}
e = html.escape


def load(arm):
    d = root / "runs" / case / arm
    folders = sorted(p for p in d.iterdir() if p.is_dir()) if d.exists() else []
    best, log = None, []
    for f in folders:
        rp = f / "report.json"
        if not rp.exists():
            log.append((f.name, "no report (invalid or prepare-only)"))
            continue
        r = json.loads(rp.read_text(encoding="utf-8-sig"))
        st = r["validation"]["status"]
        log.append((f.name, st))
        if st == "valid":
            best = r
    return best, log


data = {a: load(a) for a in ARMS}
caps = []
for a in ARMS:
    rep = data[a][0]
    for c in (rep["results"] if rep else []):
        if c["capability"] not in caps:
            caps.append(c["capability"])


def pill(v):
    return '<span class="p %s">%s</span>' % (COL.get(v, "n"), e(v.replace("_", " ")))


def find(rep, cap):
    return next((c for c in rep["results"] if c["capability"] == cap), None) if rep else None


rows, ndiff = "", 0
for cap in caps:
    cells, keys = "", set()
    for a in ARMS:
        c = find(data[a][0], cap)
        if not c:
            cells += '<td class="miss">not claimed</td>'
            keys.add(None)
            continue
        keys.add((c["assertion"], c["evidence_status"], c["ground_truth_status"]))
        tip = e(c["explanation"] + " | " + c["evidence_reason"], quote=True)
        cells += ('<td title="%s"><b>%s</b><br>evidence %s<br>truth %s</td>'
                  % (tip, e(c["assertion"]), pill(c["evidence_status"]), pill(c["ground_truth_status"])))
    diff = len(keys) > 1
    ndiff += diff
    rows += '<tr class="%s"><th>%s%s</th>%s</tr>' % ("diff" if diff else "", e(cap), " ⚠" if diff else "", cells)

head_meta, summ = "", ""
for a in ARMS:
    rep, log = data[a]
    if not rep:
        head_meta += "<td>no valid run</td>"
        continue
    m, s = rep["meta"], rep["summary"]
    att = "<br>".join("%s: %s" % (e(n[:19]), e(t)) for n, t in log)
    head_meta += ("<td>%s · %s<br>prompt %s · %s<br>%s<br><small>%s</small></td>"
                  % (e(m["model"]), e(m["collection"]), e(m["prompt_version"]), e(m["date"][:19]),
                     e(rep["stages"].get("quarantine", "no quarantine step")), att))
    summ += ("<td>ev: %d sup / %d con / %d unp / %d n.c.<br>truth: %d ok / %d bad / %d unk / %d n.a.<br>"
             "false accusations: %d · missed: %d</td>"
             % (s["evidence"]["supported"], s["evidence"]["contradicted"], s["evidence"]["unproven"],
                s["evidence"]["not_checkable"], s["ground_truth"]["correct"], s["ground_truth"]["incorrect"],
                s["ground_truth"]["unknown"], s["ground_truth"]["not_applicable"],
                len(s["false_accusations"]), len(s["missed_behaviors"])))

th = "".join("<th>%s</th>" % a for a in ARMS)
page = """<!doctype html><meta charset=utf-8><title>TruthLens %(case)s comparison</title>
<style>body{font:14px system-ui,sans-serif;margin:24px;color:#1a1a1a}table{border-collapse:collapse;width:100%%;margin-bottom:24px}
th,td{border:1px solid #ccc;padding:8px;vertical-align:top;text-align:left}thead th{background:#f0f0f0}
tr.diff{background:#fff6dd}.miss{color:#888}.p{padding:1px 7px;border-radius:9px;font-size:12px}
.g{background:#cfeccf}.r{background:#f6c5c5}.a{background:#fde7a8}.n{background:#e3e3e3}small{color:#555}</style>
<h2>%(case)s: arm comparison (claims matched by capability)</h2>
<p>Highlighted rows (%(nd)d) = arms differ. Hover a cell for the model's explanation and the verifier's reason.
Only the newest <b>valid</b> run per arm is shown; every attempt is listed under each arm.</p>
<table><thead><tr><th>Run</th>%(th)s</tr></thead>
<tr><th>Metadata and attempts</th>%(hm)s</tr><tr><th>Totals</th>%(sm)s</tr></table>
<table><thead><tr><th>Capability</th>%(th)s</tr></thead>%(rows)s</table>
<p><small>Evidence = deterministic check against Frida runs. Truth = answer key. Absence claims are limited to the runs performed.</small></p>
""" % {"case": e(case), "nd": ndiff, "th": th, "hm": head_meta, "sm": summ, "rows": rows}

out = root / "runs" / case / "comparison.html"
out.write_text(page, encoding="utf-8")
print("Wrote", out)
