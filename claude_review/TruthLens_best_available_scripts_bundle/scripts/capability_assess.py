#!/usr/bin/env python3
"""TruthLens capability assessment: combine static findings and per-run runtime evidence.  Owner: Ania.

Usage (repo root):  python scripts/capability_assess.py            -> assessment/<caseNN>.json and a printed summary

Inputs per case
  samples/<case>/capabilities.json   the capabilities to assess (written by the analysts, see example below)
  samples/<case>/ground_truth.json   function addresses (filled from the symbol build; unfilled 0xFILL_IN addresses stop the run)
  bins/<caseNN>.exe or bins/<caseNN> the tested binary (identified by SHA-256)
  evidence/<caseNN>/callgraph.json   from callgraph_objdump.py (tri-state reachability, library calls per function)
  evidence/<caseNN>/frida*.json      one file per run; docs/jobs/<job_id>.json gives the conditions of that run

capabilities.json example:
  {"capabilities": [{"capability": "file write", "function": "write_marker",
                     "indicators": ["truthlens_marker"], "api_evidence": ["fopen", "fwrite", "CreateFileA", "WriteFile"],
                     "runtime_fact": "files_written"}]}

Evidence states (not mutually exclusive; a capability gets every state its evidence supports):
  indicator_only, implemented, reachable, conditional, dormant_in_analysed_path, observed, unverified
Each state carries its basis. Nothing is merged across runs: every run is listed with its own conditions.

Run validity: a Frida run with timed_out, with hook_errors, or in which the capability's function was not hooked is INVALID for
negative evidence. Its events still count as positive evidence ("observed"), but its silence is never used as "not observed":
it cannot make a capability conditional or dormant. Excluded runs are listed in the record with the reason.

api_evidence is matched by exact function name (case-insensitive, ignoring "@plt"/"@version" suffixes and "__imp_"), not by substring:
"fopen" matches "fopen@plt"; "open" does not match "fopen" or "popen". CreateFileA and CreateFileW are different names.
"""
import argparse, glob, hashlib, json, os, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import correlate as co

ADDR_OK = re.compile(r"(0[xX])?[0-9a-fA-F]+")


def load(p):
    with open(p, encoding="utf-8-sig") as f:
        return json.load(f)


def sha(p):
    return hashlib.sha256(open(p, "rb").read()).hexdigest() if p and os.path.isfile(p) else None


def norm_api(name):
    """Exact-name form of an API name: no @plt/@GLIBC suffix, no __imp_ prefix, lower case."""
    n = re.sub(r"@.*$", "", str(name))
    return re.sub(r"^__imp_", "", n).strip().lower()


def address_errors(gt, caps, gt_path):
    """Messages for capability functions whose address is missing, unfilled (0xFILL_IN) or not hexadecimal."""
    addrs, errs = gt.get("addresses", {}), []
    for c in caps:
        fn = c.get("function")
        if not fn:
            continue
        if fn not in addrs:
            errs.append("capability %r names function %r, which is not in \"addresses\" of %s" % (c.get("capability"), fn, gt_path))
        elif not ADDR_OK.fullmatch(str(addrs[fn]).strip()):
            errs.append("function %r has the address %r in %s, which is not filled in. Copy the real addresses from the SYMBOL build first "
                        "(bash scripts/build_case.sh <caseNN>, or python scripts/fill_addresses.py %s bins/<caseNN>_sym.exe)" % (fn, addrs[fn], gt_path, gt_path))
    return errs


def run_problems(facts, fn):
    """Reasons a run cannot be used as NEGATIVE evidence (empty list = valid run)."""
    problems = []
    if facts.get("timed_out"):
        problems.append("the run timed out and was killed before it finished")
    he = facts.get("hook_errors") or []
    if he:
        problems.append("hook errors: " + "; ".join("%s: %s" % (e.get("name"), e.get("err")) for e in he))
    if fn and fn not in (facts.get("function_hits") or {}):
        problems.append("function %s was not hooked in this run (no entry in function_hits)" % fn)
    return problems


def static_reachability(cg, fn):
    """(value True|False|None, basis). None = unknown."""
    if not cg or not fn:
        return None, "no call graph evidence"
    f = cg["facts"]
    if "reachability" in f:
        if fn in f["reachability"]:
            return f["reachability"][fn], f.get("reachability_basis", {}).get(fn, "")
        return None, "function not covered by callgraph.json"
    if fn in f.get("reachable", {}):                     # older callgraph.json: boolean only
        return bool(f["reachable"][fn]), "from an older callgraph.json (boolean only; unknown results were not distinguished)"
    return None, "function not covered by callgraph.json"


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
        lib = cg["facts"].get("library_calls_by_function", {}).get(fn, []) if (cg and fn) else []
        wanted = {norm_api(x) for x in c.get("api_evidence", [])}
        apis = sorted(a for a in lib if norm_api(a) in wanted)             # exact names, not substrings
        implemented = bool(apis) if c.get("api_evidence") else (fn in gt.get("addresses", {}))
        if implemented:
            states.append("implemented"); basis["implemented"] = "function %s calls %s" % (fn, ", ".join(apis)) if apis else "function %s exists" % fn
        elif inds:
            states.append("indicator_only"); basis["indicator_only"] = "indicator strings present (%s) but no implementing function with the expected API calls was found" % ", ".join(inds)
        reach, reach_basis = static_reachability(cg, fn)
        if cg:
            refs.append(os.path.relpath(cgp, root).replace("\\", "/"))
            limits.append("reachability covers direct calls from main only")
        if reach is True:
            states.append("reachable"); basis["reachable"] = "direct-call path from main (callgraph_objdump)"
        elif reach is None and cg:
            limits.append("static reachability is UNKNOWN for %s: %s" % (fn, reach_basis))

        per_run = []
        for r in runs:
            f = r["facts"]
            problems = run_problems(f, fn)
            hooked = bool(fn) and fn in (f.get("function_hits") or {})
            hit = ((f["function_hits"].get(fn) or 0) > 0) if hooked else None
            effect = bool(f.get(rt)) if rt else None
            if fn and rt:
                obs = bool(hit) and bool(effect)
            elif fn:
                obs = bool(hit)
            else:
                obs = bool(effect)
            valid = not problems
            per_run.append({"run": r["label"], "function_ran": hit, "effect_observed": effect, "observed": obs,
                            "valid_for_negative_evidence": valid, "problems": problems,
                            "counted_as": "observed" if obs else ("not observed" if valid else "excluded: invalid run, no negative evidence drawn from it"),
                            "conditions": sorted(r["conds"]), "evidence": r["file"]})
            refs.append(r["file"])
        on = [(r, p) for r, p in zip(runs, per_run) if p["observed"]]
        off_valid = [(r, p) for r, p in zip(runs, per_run) if not p["observed"] and p["valid_for_negative_evidence"]]
        off_invalid = [p for p in per_run if not p["observed"] and not p["valid_for_negative_evidence"]]
        seen_any = bool(on)
        if seen_any:
            states.append("observed"); basis["observed"] = "runs: " + ", ".join(p["run"] for _, p in on)
        for p in off_invalid:
            limits.append("run %s excluded from negative evidence: %s" % (p["run"], "; ".join(p["problems"])))
        trigger = ""
        if seen_any and off_valid:
            states.append("conditional")
            ex_on = set.intersection(*[r["conds"] for r, _ in on]) - set.union(*[r["conds"] for r, _ in off_valid])
            ex_off = set.intersection(*[r["conds"] for r, _ in off_valid]) - set.union(*[r["conds"] for r, _ in on])
            trigger = ("occurs when: " + ", ".join(sorted(ex_on))) if ex_on else (("suppressed when: " + ", ".join(sorted(ex_off))) if ex_off else "runs differ but the job files do not show why")
            basis["conditional"] = trigger
        elif seen_any and off_invalid:
            limits.append("whether the behavior is conditional could not be assessed: every run without it is invalid")
        if runs and not seen_any and off_valid and reach is not True:
            states.append("dormant_in_analysed_path")
            how = {False: "no direct path from main and ", None: ("static reachability unknown (see limitations) and " if cg else "no static reachability analysis and ")}[reach]
            basis["dormant_in_analysed_path"] = how + "not observed in %d valid run(s)" % len(off_valid)
            limits.append("not observing it, or not finding a direct path, does not prove it can never run")
        conflict = []
        if reach is False and seen_any:
            conflict.append("static analysis found no direct path from main, but the behavior was observed (indirect or conditional path?)")
        if reach is True and off_valid and not seen_any:
            conflict.append("a direct path exists but the behavior was not observed in the valid runs (trigger not tried?)")
        no_valid_negative = bool(runs) and not seen_any and not off_valid
        if no_valid_negative:
            conflict.append("every run is invalid (%s), so absence of the behavior cannot be concluded" % "; ".join(sorted({q for p in off_invalid for q in p["problems"]})))
        if not states or conflict or not runs:
            states.append("unverified")
            basis["unverified"] = "; ".join(conflict) or ("no runtime evidence yet" if not runs else "evidence is insufficient")
        out.append({"capability": c["capability"], "function": fn, "address": gt.get("addresses", {}).get(fn), "states": states, "basis": basis,
                    "trigger": trigger, "static_reachability": {"value": reach, "basis": reach_basis},
                    "runs": per_run, "indicators_found": inds, "evidence": sorted(set(refs)), "limitations": sorted(set(limits)),
                    "binary_sha256": sha(binp)})
    return out


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--root", default=os.getcwd())
    a = ap.parse_args()
    os.makedirs(os.path.join(a.root, "assessment"), exist_ok=True)
    failed = False
    for cp in sorted(glob.glob(os.path.join(a.root, "samples", "case*", "capabilities.json"))):
        d = os.path.dirname(cp); cid = os.path.basename(d); num = re.match(r"(case\d+)", cid).group(1)
        gt_path = os.path.join(d, "ground_truth.json")
        gt, caps = load(gt_path), load(cp)["capabilities"]
        errs = address_errors(gt, caps, gt_path)
        if errs:
            failed = True
            print("ERROR %s: cannot assess this case:\n  - %s" % (cid, "\n  - ".join(errs)))
            continue
        res = assess(a.root, num, cid, gt, caps)
        json.dump({"case_id": cid, "assessments": res}, open(os.path.join(a.root, "assessment", num + ".json"), "w", encoding="utf-8"), indent=2)
        for r in res:
            excl = sum(1 for p in r["runs"] if not p["valid_for_negative_evidence"] and not p["observed"])
            print("%-8s %-22s %-14s %s%s%s" % (num, r["capability"], r["function"], "+".join(r["states"]), "  [%s]" % r["trigger"] if r["trigger"] else "",
                                              "  (%d invalid run(s) excluded)" % excl if excl else ""))
    if failed:
        sys.exit(1)


if __name__ == "__main__":
    main()
