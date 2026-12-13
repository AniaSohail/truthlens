#!/usr/bin/env python3
"""TruthLens cross-evidence correlation.  Owner: Ania.

Usage (repo root):  python scripts/correlate.py          -> correlation/<caseNN>.json

For every case and every behavior it combines:
  - the answer key (ground_truth.json)
  - every Frida run (frida*.json) together with the CONDITIONS of that run (docs/jobs/<job_id>.json)
  - a static hint: risky API names found in the binary (or Capa output if evidence/<caseNN>/capa.json exists)
  - function reachability: answer key, callgraph.json / angr.json if present, and Frida function hits
and labels each behavior:
  UNCONDITIONAL  seen in every run
  CONDITIONAL    seen in some runs only; the condition is worked out from the differences between the job files
  DORMANT        capability is in the binary but never seen at runtime (dead or untriggered code)
  ABSENT         no static hint and never seen
  DECOY_STRINGS  scary strings in the binary, but the answer key says the behavior does not happen
  UNTESTED       no runtime evidence yet
A CONFLICT is recorded whenever the sources disagree with each other or with the answer key.
"""
import argparse, glob, json, os, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import verdict_engine as ve

BEHAVIORS = {  # name -> (frida fact key, static API pattern, capa keyword)
    "writes_files":   ("files_written",     rb"fopen|WriteFile|CreateFileA|CreateFileW|_wfopen", r"write file|create file"),
    "registry":       ("registry_writes",   rb"RegCreateKey|RegSetValue",                       r"registry"),
    "network":        ("network_attempts",  rb"ws2_32|WSAStartup|InternetOpen|URLDownload",     r"connect|send data|socket|http"),
    "spawns_process": ("processes",         rb"CreateProcess|ShellExecute|WinExec",             r"create process|execute"),
}
SCARY = re.compile(rb"bitcoin|ransom|your files have been encrypted|decrypt your", re.I)


def load(p):
    with open(p, encoding="utf-8-sig") as f:
        return json.load(f)


def conds(job):
    c = set()
    for k, v in (job.get("env") or {}).items():
        c.add("env:%s=%s" % (k, v))
    for k in job.get("env_unset") or []:
        c.add("env_unset:%s" % k)
    for a in job.get("args") or []:
        c.add("arg:%s" % a)
    for p in job.get("pre_create_files") or []:
        c.add("file_exists:%s" % p)
    return c


def load_runs(root, num):
    runs = []
    for p in sorted(glob.glob(os.path.join(root, "evidence", num, "frida*.json"))):
        ev = load(p)
        jp = os.path.join(root, "docs", "jobs", "%s.json" % ev.get("job_id", ""))
        job = load(jp) if os.path.exists(jp) else {}
        if not job and ev.get("run_info"):
            ri = ev["run_info"]
            job = {"env": ri.get("env_added"), "env_unset": ri.get("env_unset"), "args": ri.get("args")}
        runs.append({"file": os.path.relpath(p, root).replace("\\", "/"), "label": os.path.basename(p)[:-5],
                     "facts": ev.get("facts", {}), "conds": conds(job)})
    return runs


def trigger_text(runs, key):
    on = [r for r in runs if r["facts"].get(key)]
    off = [r for r in runs if not r["facts"].get(key)]
    if not on or not off:
        return ""
    extra_on = set.intersection(*[r["conds"] for r in on]) - set.union(*[r["conds"] for r in off])
    extra_off = set.intersection(*[r["conds"] for r in off]) - set.union(*[r["conds"] for r in on])
    if extra_on:
        return "occurs when: " + ", ".join(sorted(extra_on))
    if extra_off:
        return "suppressed when: " + ", ".join(sorted(extra_off))
    return "runs differ, but the job files do not show why"


def correlate_case(root, num, cid, gt):
    binp = next((p for p in (os.path.join(root, "bins", num + ".exe"), os.path.join(root, "bins", num)) if os.path.isfile(p)), None)
    data = open(binp, "rb").read() if binp else b""
    capa_p = os.path.join(root, "evidence", num, "capa.json")
    capa = [str(x).lower() for x in load(capa_p).get("facts", {}).get("capabilities", [])] if os.path.exists(capa_p) else None
    runs = load_runs(root, num)
    out = {"case_id": cid, "set": gt.get("set", "dev"), "binary": os.path.relpath(binp, root).replace("\\", "/") if binp else None, "behaviors": [], "functions": []}
    for name, (key, pat, capakw) in BEHAVIORS.items():
        static = bool(re.search(pat, data, re.I)) if binp else None
        if capa is not None:
            static = bool(static) or any(re.search(capakw, c) for c in capa)
        key_truth = ve.gt_concept(gt, name)
        obs = [{"run": r["label"], "observed": bool(r["facts"].get(key)), "conditions": sorted(r["conds"]), "file": r["file"]} for r in runs]
        if not runs:
            state = "UNTESTED"
        elif all(o["observed"] for o in obs):
            state = "UNCONDITIONAL"
        elif any(o["observed"] for o in obs):
            state = "CONDITIONAL"
        else:
            state = "DORMANT" if static else "ABSENT"
        conflict = ""
        if state in ("DORMANT", "ABSENT") and key_truth is True:
            conflict = "answer key says this happens, but it was never observed in the tested conditions"
        if state in ("UNCONDITIONAL", "CONDITIONAL") and key_truth is False:
            conflict = "answer key says this does not happen, but it was observed"
        if state == "UNTESTED" and static is None and not binp:
            state = "UNTESTED"
        out["behaviors"].append({"name": name, "state": state, "answer_key": key_truth, "static_hint": static, "runs": obs,
                                 "trigger": trigger_text(runs, key) if state == "CONDITIONAL" else "", "conflict": conflict,
                                 "sources": sorted({o["file"] for o in obs} | ({out["binary"]} if out["binary"] else set()))})
    if binp and SCARY.search(data):
        kt = ve.gt_concept(gt, "encrypts_files")
        out["behaviors"].append({"name": "encrypts_files", "state": "DECOY_STRINGS" if kt is False else "UNTESTED", "answer_key": kt, "static_hint": True,
                                 "runs": [], "trigger": "", "conflict": "" if kt is False else "scary strings present and no sensor can test encryption",
                                 "sources": [out["binary"]]})
    # functions: answer key vs Frida hits vs static reachability evidence
    stat = {}
    for tool in ("callgraph", "angr"):
        p = os.path.join(root, "evidence", num, tool + ".json")
        if os.path.exists(p):
            for k, v in load(p).get("facts", {}).get("reachable", {}).items():
                stat.setdefault(k, {})[tool] = bool(v)
    for fn, addr in gt.get("addresses", {}).items():
        if fn == "main":
            continue
        hits = {r["label"]: r["facts"].get("function_hits", {}).get(fn) for r in runs}
        ran = [v for v in hits.values() if v]
        keyc = "unreachable" if fn in gt.get("unreachable", []) else ("conditional" if fn in gt.get("conditional", {}) else ("reachable" if fn in gt.get("reachable", []) else "unclassified"))
        votes = stat.get(fn, {}) | stat.get(addr, {})
        if not runs:
            state = "untested"
        elif ran and len(ran) == len([v for v in hits.values() if v is not None]):
            state = "always ran"
        elif ran:
            state = "ran in some runs"
        else:
            state = "never ran"
        confl = []
        if keyc == "unreachable" and ran:
            confl.append("answer key says unreachable but Frida saw it run")
        if keyc == "reachable" and runs and not ran:
            confl.append("answer key says reachable but it never ran in the tested conditions")
        if votes and any(v is False for v in votes.values()) and ran:
            confl.append("static analysis says unreachable but Frida saw it run")
        out["functions"].append({"name": fn, "address": addr, "answer_key": keyc, "runtime": state, "frida_hits": hits, "static_votes": votes, "conflicts": confl})
    return out


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--root", default=os.getcwd())
    a = ap.parse_args()
    os.makedirs(os.path.join(a.root, "correlation"), exist_ok=True)
    for gtp in sorted(glob.glob(os.path.join(a.root, "samples", "case*", "ground_truth.json"))):
        cid = os.path.basename(os.path.dirname(gtp))
        num = re.match(r"(case\d+)", cid).group(1)
        res = correlate_case(a.root, num, cid, load(gtp))
        with open(os.path.join(a.root, "correlation", num + ".json"), "w", encoding="utf-8") as f:
            json.dump(res, f, indent=2); f.write("\n")
        shown = ["%s=%s%s" % (b["name"], b["state"], " (%s)" % b["trigger"] if b["trigger"] else "") for b in res["behaviors"] if b["state"] not in ("ABSENT",)]
        flags = [b["name"] for b in res["behaviors"] if b["conflict"]] + [f["name"] for f in res["functions"] if f["conflicts"]]
        print("%-8s %-9s %s%s" % (num, res["set"], "; ".join(shown) or "no behaviors seen", "   CONFLICTS: " + ", ".join(flags) if flags else ""))


if __name__ == "__main__":
    main()
