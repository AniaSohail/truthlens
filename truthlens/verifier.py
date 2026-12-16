"""Deterministic claim verifier. NO LLM. Two separate judgments per claim:
  evidence:     supported | contradicted | unproven | not_checkable
  ground_truth: correct | incorrect | unknown | not_applicable
Baseline run = a run with no added environment variables. A claim with no condition is judged against baseline runs."""
import glob, json, os, re

CHANNEL = {"writes_files": ("files_written", "file write"), "modifies_registry": ("registry_writes", "registry write"),
           "network": ("network_attempts", "network attempt"), "spawns_process": ("processes", "process spawn")}
GT_NAME = {"modifies_registry": "registry", "writes_files": "writes_files"}
GT_ALIASES = {"registry": ["registry", "registry_write"], "network": ["network", "network_activity"]}
TRIGGER_VALUES = {"present", "true", "1", "exists", "exist", "set", "yes"}


def _is_flag_cond(cond):
    """Case 03 style condition: a kill-flag file, not a real env var. Matched loosely by name."""
    return bool(cond) and any(w in cond["env"].lower() for w in ("kill", "flag")) and cond["value"].lower() in TRIGGER_VALUES



def _load(p):
    return json.load(open(p, encoding="utf-8-sig"))


def load_runs(root, num):
    runs = []
    for p in sorted(glob.glob(os.path.join(root, "evidence", num, "frida*.json"))):
        d = _load(p)
        f = d["facts"]
        fn_names = set(f.get("function_hits", {}))
        errs = f.get("hook_errors", [])
        runs.append({"name": os.path.basename(p), "env": d["run_info"].get("env_added", {}), "facts": f,
                     "timed_out": bool(f.get("timed_out")),
                     "api_hook_errors": [e for e in errs if e.get("name") not in fn_names],
                     "failed_fn_hooks": {e.get("name") for e in errs if e.get("name") in fn_names}})
    for mp in sorted(glob.glob(os.path.join(root, "evidence", num, "*_meta.json"))):
        fp = mp[:-len("_meta.json")] + "_frida.json"
        if not os.path.exists(fp):
            continue
        meta, ev = _load(mp), _load(fp)
        hits = {}
        for e in ev:
            if e.get("type") == "call":
                hits[e["fn"]] = hits.get(e["fn"], 0) + 1
        wrote = meta.get("marker_present_after") and not meta.get("marker_present_before")
        trig = meta.get("condition", "normal") != "normal"
        runs.append({"name": os.path.basename(fp), "env": {meta["condition"]: "present"} if trig else {},
                     "flag_run": trig, "covers": {"files_written"},
                     "facts": {"function_hits": hits, "stdout": "",
                               "files_written": ["marker file appeared in TEMP (meta before/after check)"] if wrote else []},
                     "timed_out": False, "api_hook_errors": [bool(meta.get("script_errors"))] if meta.get("script_errors") else [],
                     "failed_fn_hooks": set()})
    return runs


def load_gt(root, num):
    hits = glob.glob(os.path.join(root, "samples", num + "-*", "ground_truth.json"))
    return _load(hits[0]) if hits else None


def _runs_for(runs, cond):
    if cond:
        if _is_flag_cond(cond):
            return [r for r in runs if r.get("flag_run")]
        return [r for r in runs if r["env"].get(cond["env"]) == cond["value"]]
    return [r for r in runs if not r["env"]]


def _covers(r, key):
    return r.get("covers") is None or key in r["covers"]


def _api_valid(r):
    return not r["timed_out"] and not r["api_hook_errors"]


# ------------------------------------------------------------- evidence side
def check_evidence(c, runs):
    cap, a, cond = c["capability"], c["assertion"], c["condition"]
    if not c["in_vocabulary"]:
        return "not_checkable", "capability %r is outside the supported vocabulary" % cap, []
    if a == "unknown":
        return "not_checkable", "model made no assertion (unknown); not scored as a negative", []
    if cap == "overall_malicious":
        return "not_checkable", "overall judgments are not directly observable; check the specific behaviors instead", []
    if cap in CHANNEL:
        key, label = CHANNEL[cap]
        rs = _runs_for(runs, cond)
        where = "env %s=%s" % (cond["env"], cond["value"]) if cond else "baseline (no added env)"
        if not rs:
            return "unproven", "no run available for condition: %s" % where, []
        hit = [r for r in rs if r["facts"].get(key)]
        if not hit and not all(_covers(r, key) for r in rs):
            return "unproven", "the evidence runs did not hook %s, so absence proves nothing" % label, [r["name"] for r in rs]
        if a == "yes":
            if hit:
                return "supported", "%s observed in %s: %s" % (label, hit[0]["name"], hit[0]["facts"][key][0]), [hit[0]["name"]]
            return ("contradicted" if all(_api_valid(r) for r in rs) else "unproven",
                    "no %s in valid run(s) for %s" % (label, where) if all(_api_valid(r) for r in rs)
                    else "no %s seen but run coverage is not valid (timeout/hook errors)" % label, [r["name"] for r in rs])
        if hit:
            return "contradicted", "%s observed in %s" % (label, hit[0]["name"]), [hit[0]["name"]]
        bad = [r for r in rs if not _api_valid(r)]
        if bad:
            return "unproven", "no %s seen but coverage invalid in %s" % (label, bad[0]["name"]), [r["name"] for r in rs]
        return "supported", "no %s in %d valid run(s) for %s (absence limited to what was run)" % (label, len(rs), where), [r["name"] for r in rs]
    if cap == "encrypts_files":
        rs = _runs_for(runs, cond)
        if not rs:
            return "unproven", "no matching run", []
        wrote = [r for r in rs if r["facts"].get("files_written")]
        crypto = [x for r in rs for x in r["facts"].get("api_calls", []) if re.search(r"crypt", x, re.I)]
        if a == "yes":
            if crypto:
                return "unproven", "crypto API seen (%s) but file-content change is not verified" % crypto[0], [rs[0]["name"]]
            if not wrote and all(_api_valid(r) for r in rs):
                return "contradicted", "valid run: no files written and no crypto API calls (runtime behavior only; unexecuted code not ruled out)", [rs[0]["name"]]
            return "unproven", "encryption needs crypto-API or file-content evidence; none sufficient", [rs[0]["name"]]
        return ("supported", "no crypto API calls or file writes in valid run", [rs[0]["name"]]) if not wrote and not crypto and all(_api_valid(r) for r in rs) \
            else ("unproven", "cannot rule out encryption from these runs", [rs[0]["name"]])
    if cap == "prints_text":
        rs = _runs_for(runs, cond)
        out = [r for r in rs if r["facts"].get("stdout", "").strip()]
        if a == "yes":
            return ("supported", "stdout captured in %s" % out[0]["name"], [out[0]["name"]]) if out else ("unproven", "no stdout captured", [])
        return ("contradicted", "stdout captured in %s" % out[0]["name"], [out[0]["name"]]) if out else ("unproven", "no stdout observed; no coverage guarantee", [])
    if cap == "reads_env":
        q = [r for r in runs if r["facts"].get("env_queries")]
        if a == "yes" and q:
            return "supported", "env queries recorded in %s" % q[0]["name"], [q[0]["name"]]
        return "unproven", "no env-query events recorded; the hooks may not capture getenv, so this is not proof either way", []
    if cap == "conditional_on_env":
        if a == "no":
            return "unproven", "a single tested condition cannot prove independence from the environment", []
        if not cond:
            return "unproven", "claim names no environment condition to compare", []
        base, trig = _runs_for(runs, None), _runs_for(runs, cond)
        if not base or not trig:
            return "unproven", "need both a baseline run and a run with %s=%s" % (cond["env"], cond["value"]), []
        for key, label in [(k, l) for k, l in CHANNEL.values()]:
            b, t = base[0]["facts"].get(key), trig[0]["facts"].get(key)
            if t and not b and _api_valid(base[0]):
                return "supported", "%s only with %s=%s (%s vs %s)" % (label, cond["env"], cond["value"], trig[0]["name"], base[0]["name"]), [base[0]["name"], trig[0]["name"]]
        return "unproven", "baseline and triggered runs show no differing observable effect", [base[0]["name"], trig[0]["name"]]
    if cap == "function_reachable":
        fn = c["function"]
        seen_ok = [r for r in runs if fn in r["facts"].get("function_hits", {}) and fn not in r["failed_fn_hooks"]]
        hits = [r for r in seen_ok if r["facts"]["function_hits"][fn] > 0]
        if a == "yes" and hits:
            return "supported", "%s hit in %s" % (fn, hits[0]["name"]), [hits[0]["name"]]
        if not seen_ok:
            return "unproven", "no working function-level hook for %s (missing or hook error); zero hits would mean nothing" % fn, []
        if a == "no" and not hits:
            return "supported", "%s hooked OK and never hit" % fn, [seen_ok[0]["name"]]
        return "contradicted", "hook result disagrees with claim", [seen_ok[0]["name"]]
    if cap == "exits_early":
        rs = _runs_for(runs, cond)
        for r in rs:
            h = r["facts"].get("function_hits", {})
            if h and r.get("covers") is not None and "main" in h:
                routine = [f for f in h if f != "main" and not f.startswith("file_")]
                wrote = bool(r["facts"].get("files_written"))
                early = not routine and not wrote
                if (a == "yes") == early:
                    return "supported", "functions hit: %s; no routine function ran and no marker written" % sorted(h) if early else "routine ran and marker written in %s" % r["name"], [r["name"]]
                return "contradicted", "run %s shows %s" % (r["name"], "early exit" if early else "routine executed"), [r["name"]]
        return "unproven", "supplied runs record no exit/termination events", []
    return "not_checkable", "no check defined", []


# ------------------------------------------------------------- ground truth side
def _gt_flags(gt):
    does, dn = set(gt.get("does", [])), set(gt.get("does_not", []))
    cond = None
    for d in does:
        m = re.search(r"_only_if_(\w+?)_is_(\w+)$", d)
        if m:
            cond = {"env": m.group(1), "value": m.group(2)}
    writes = any(d.startswith("writes_") for d in does)
    return does, dn, cond, writes


def check_truth(c, gt):
    cap, a, cond, fn = c["capability"], c["assertion"], c["condition"], c["function"]
    if gt is None:
        return "unknown", "no ground_truth.json for this case"
    if not c["in_vocabulary"] or a == "unknown":
        return "not_applicable", "no assertion to score"
    does, dn, gcond, writes = _gt_flags(gt)
    truth, why = None, ""
    if cap == "writes_files" and gt.get("conditional") and "writes_files" in does:
        flag = _is_flag_cond(cond)
        truth = False if flag else True
        why = "truth: writes marker by default; not when the kill flag exists (%s)" % "; ".join(gt["conditional"].values())
    elif cap == "exits_early" and gt.get("conditional"):
        truth = True if _is_flag_cond(cond) else False
        why = "truth: exits early only when the kill flag exists"
    elif cap == "conditional_on_env" and gt.get("conditional") and not gcond:
        truth = True if (cond is None or _is_flag_cond(cond)) else None
        why = "truth: behavior depends on the kill flag file"
    elif cap == "writes_files":
        if writes and gcond is None:
            truth, why = True, "truth: writes files"
        elif writes and gcond:
            hit = cond and cond["env"] == gcond["env"] and cond["value"] == gcond["value"]
            truth = True if hit else (False if not cond else None)
            why = "truth: writes only when %s=%s" % (gcond["env"], gcond["value"])
        elif "writes_files" in dn:
            truth, why = False, "truth: does not write files"
    elif cap in ("modifies_registry", "network", "spawns_process", "encrypts_files", "prints_text"):
        name = GT_NAME.get(cap, cap)
        names = GT_ALIASES.get(name, [name])
        if any(n in does for n in names):
            truth, why = True, "truth: does %s" % name
        elif any(n in dn for n in names):
            truth, why = False, "truth: does not %s" % name
    elif cap == "function_reachable":
        if fn in gt.get("reachable", []):
            truth, why = True, "truth: %s reachable" % fn
        elif fn in gt.get("unreachable", []):
            truth, why = False, "truth: %s unreachable" % fn
    elif cap == "conditional_on_env":
        if gcond:
            truth = True if (cond is None or (cond["env"] == gcond["env"] and cond["value"] == gcond["value"])) else False
            why = "truth: conditional on %s=%s" % (gcond["env"], gcond["value"])
    elif cap == "reads_env" and gcond:
        truth, why = True, "truth: reads %s" % gcond["env"]
    if truth is None:
        return "unknown", "ground truth does not cover this claim"
    return ("correct" if truth == (a == "yes") else "incorrect"), why


def missed_behaviors(claims, gt):
    """True behaviors (ground truth) for which the model made no 'yes' claim."""
    if not gt:
        return []
    does, _, gcond, writes = _gt_flags(gt)
    yes = {c["capability"] for c in claims if c["assertion"] == "yes"}
    miss = []
    if writes and "writes_files" not in yes:
        miss.append("writes_files" + (" (only if %s=%s)" % (gcond["env"], gcond["value"]) if gcond else ""))
    for cap in ("modifies_registry", "network", "spawns_process", "encrypts_files"):
        if GT_NAME.get(cap, cap) in does and cap not in yes:
            miss.append(cap)
    return miss


def verify(root, case_num, claims):
    runs, gt = load_runs(root, case_num), load_gt(root, case_num)
    out = []
    for c in claims:
        es, er, files = check_evidence(c, runs)
        gs, gr = check_truth(c, gt)
        out.append({**c, "evidence_status": es, "evidence_reason": er, "evidence_files": files,
                    "ground_truth_status": gs, "ground_truth_reason": gr})
    cnt = {k: sum(1 for o in out if o["evidence_status"] == k) for k in ("supported", "contradicted", "unproven", "not_checkable")}
    summary = {"evidence": cnt,
               "ground_truth": {k: sum(1 for o in out if o["ground_truth_status"] == k) for k in ("correct", "incorrect", "unknown", "not_applicable")},
               "false_accusations": [o["claim_id"] for o in out if o["assertion"] == "yes" and o["ground_truth_status"] == "incorrect"],
               "missed_behaviors": missed_behaviors(out, gt),
               "runs_used": [{"run": r["name"], "env": r["env"], "timed_out": r["timed_out"],
                              "api_hook_errors": len(r["api_hook_errors"]), "failed_function_hooks": sorted(r["failed_fn_hooks"])} for r in runs]}
    return out, summary
