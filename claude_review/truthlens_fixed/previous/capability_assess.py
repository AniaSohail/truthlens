#!/usr/bin/env python3
"""TruthLens capability assessment: combine static findings and per-run runtime evidence.  Owner: Ania.

Usage (repo root):  python scripts/capability_assess.py            -> assessment/<caseNN>.json and a printed summary

Inputs per case
  samples/<case>/capabilities.json   the capabilities to assess (written by the analysts, see example below)
  samples/<case>/ground_truth.json   function addresses (filled from the symbol build)
  bins/<caseNN>.exe or bins/<caseNN> the tested binary (identified by SHA-256)
  evidence/<caseNN>/callgraph.json   from callgraph_objdump.py (reachability by direct calls from main, library calls per function)
  evidence/<caseNN>/frida*.json      one file per run; docs/jobs/<job_id>.json gives the conditions of that run

capabilities.json example:
  {"capabilities": [{"capability": "file write", "function": "write_marker",
                     "indicators": ["truthlens_marker"], "api_evidence": ["fopen", "fwrite", "CreateFileA", "WriteFile"],
                     "runtime_fact": "files_written"}]}

Evidence states (not mutually exclusive; a capability gets every state its evidence supports):
  indicator_only, implemented, reachable, conditional, dormant_in_analysed_path, observed, unverified
Each state carries its basis. Nothing is merged across runs: every run is listed with its own conditions.
"""
import argparse, glob, hashlib, json, os, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import correlate as co


def load(p):
    with open(p, encoding="utf-8-sig") as f:
        return json.load(f)


def sha(p):
    return hashlib.sha256(open(p, "rb").read()).hexdigest() if p and os.path.isfile(p) else None


def assess(root, num, cid, gt, caps):
    binp = next((p for p in (os.path.join(root, "bins", num + ".exe"), os.path.join(root, "bins", num)) if os.path.isfile(p)), None)
    data = open(binp, "rb").read() if binp else b""
    cgp = os.path.join(root, "evidence", num, "callgraph.json")
    cg = load(cgp) if os.path.exists(cgp) else None
    runs = co.load_runs(root, num)
    out = []
    for c in caps:
        fn, rt = c.get("function"), c.get("runtime_fact")
        states, basis, limits, refs = [], {}, [], []
        inds = [i for i in c.get("indicators", []) if re.search(re.escape(i).encode(), data, re.I)]
        apis = []
        if cg and fn in cg["facts"].get("library_calls_by_function", {}):
            apis = [a for a in cg["facts"]["library_calls_by_function"][fn] if any(re.search(re.escape(x), a, re.I) for x in c.get("api_evidence", []))]
        implemented = bool(apis) if c.get("api_evidence") else (fn in gt.get("addresses", {}))
        if implemented:
            states.append("implemented"); basis["implemented"] = "function %s calls %s" % (fn, ", ".join(apis)) if apis else "function %s exists" % fn
        elif inds:
            states.append("indicator_only"); basis["indicator_only"] = "indicator strings present (%s) but no implementing function with the expected API calls was found" % ", ".join(inds)
        reach = cg["facts"]["reachable"].get(fn) if cg and fn else None
        if cg:
            refs.append(os.path.relpath(cgp, root).replace("\\", "/"))
            limits.append("reachability covers direct calls from main only")
        if reach is True:
            states.append("reachable"); basis["reachable"] = "direct-call path from main (callgraph_objdump)"
        per_run, seen_any, unseen_any = [], False, False
        for r in runs:
            f = r["facts"]
            hit = (f.get("function_hits", {}).get(fn) or 0) > 0 if fn else None
            fact = bool(f.get(rt)) if rt else None
            obs = bool(hit) if rt is None else (bool(hit) and fact) if fn and rt else fact
            per_run.append({"run": r["label"], "function_ran": hit, "effect_observed": fact, "observed": obs, "conditions": sorted(r["conds"]), "evidence": r["file"]})
            refs.append(r["file"])
            seen_any |= bool(obs); unseen_any |= not obs
        if seen_any:
            states.append("observed"); basis["observed"] = "runs: " + ", ".join(p["run"] for p in per_run if p["observed"])
        trigger = ""
        if seen_any and unseen_any:
            states.append("conditional")
            on = [r for r, p in zip(runs, per_run) if p["observed"]]; off = [r for r, p in zip(runs, per_run) if not p["observed"]]
            ex_on = set.intersection(*[r["conds"] for r in on]) - set.union(*[r["conds"] for r in off])
            ex_off = set.intersection(*[r["conds"] for r in off]) - set.union(*[r["conds"] for r in on])
            trigger = ("occurs when: " + ", ".join(sorted(ex_on))) if ex_on else (("suppressed when: " + ", ".join(sorted(ex_off))) if ex_off else "runs differ but the job files do not show why")
            basis["conditional"] = trigger
        if runs and not seen_any and (reach is False or reach is None):
            states.append("dormant_in_analysed_path")
            basis["dormant_in_analysed_path"] = ("not reachable by direct calls from main and " if reach is False else "no reachability analysis; ") + "not observed in %d tested run(s)" % len(runs)
            limits.append("not observing it, or not finding a direct path, does not prove it can never run")
        conflict = []
        if reach is False and seen_any:
            conflict.append("static analysis found no direct path from main, but the behavior was observed (indirect or conditional path?)")
        if reach is True and runs and not seen_any:
            conflict.append("a direct path exists but the behavior was not observed in the tested conditions (trigger not tried?)")
        if not states or conflict or not runs:
            states.append("unverified")
            basis["unverified"] = "; ".join(conflict) or ("no runtime evidence yet" if not runs else "evidence is insufficient")
        out.append({"capability": c["capability"], "function": fn, "address": gt.get("addresses", {}).get(fn), "states": states, "basis": basis,
                    "trigger": trigger, "runs": per_run, "indicators_found": inds, "evidence": sorted(set(refs)), "limitations": sorted(set(limits)),
                    "binary_sha256": sha(binp)})
    return out


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--root", default=os.getcwd())
    a = ap.parse_args()
    os.makedirs(os.path.join(a.root, "assessment"), exist_ok=True)
    for cp in sorted(glob.glob(os.path.join(a.root, "samples", "case*", "capabilities.json"))):
        d = os.path.dirname(cp); cid = os.path.basename(d); num = re.match(r"(case\d+)", cid).group(1)
        res = assess(a.root, num, cid, load(os.path.join(d, "ground_truth.json")), load(cp)["capabilities"])
        json.dump({"case_id": cid, "assessments": res}, open(os.path.join(a.root, "assessment", num + ".json"), "w", encoding="utf-8"), indent=2)
        for r in res:
            print("%-8s %-22s %-14s %s%s" % (num, r["capability"], r["function"], "+".join(r["states"]), "  [%s]" % r["trigger"] if r["trigger"] else ""))


if __name__ == "__main__":
    main()
