#!/usr/bin/env python3
"""TruthLens verdict engine v1.  Owner: Ania.

Usage (from repo root):
    python scripts/verdict_engine.py                       # every claims/caseNN/<model>.json
    python scripts/verdict_engine.py --case case01 --model claude
    python scripts/verdict_engine.py --root tests/demo     # demo data

Reads   samples/caseNN-*/ground_truth.json, claims/caseNN/<model>.json, evidence/caseNN/*.json
Writes  verdicts/caseNN/<model>.json

Each claim -> CONFIRMED | CONTRADICTED | UNVERIFIABLE.  Real behaviors the AI never
mentioned -> "missed".  Accuracy = CONFIRMED / (CONFIRMED + CONTRADICTED).

Reachability claims use up to three methods (callgraph.json, angr.json, Frida function
hits).  If all available methods agree, that is the answer.  If they disagree, the answer
follows the Frida runtime result and the case is flagged "tool_disagreement".
callgraph.json / angr.json format:  {"facts": {"reachable": {"<name or 0xADDR>": true|false}}}

v1 reads claim TEXT with keyword rules (clause by clause, negation aware). It is
deliberately simple; anything it cannot map stays UNVERIFIABLE and is listed, never guessed.
"""
import argparse, glob, json, os, re, sys

TRIVIAL = {"prints_text", "formats_text"}
ENV_NOISE = {"TEMP", "TMP", "TZ", "PATH", "COMSPEC", "SYSTEMROOT", "WINDIR"}
SECURITY_CONCEPTS = ["encrypts_files", "writes_files", "registry", "network",
                     "spawns_process", "reads_env", "kill_switch"]

CONCEPTS = {
    "encrypts_files": r"encrypt|ransom|cipher|\bcrypto|lock(s|ed|ing)? (the |their |user )?files",
    "network": r"network|socket|http|\bc2\b|c&c|command[- ]and[- ]control|beacon|download|upload|"
               r"exfiltrat|remote server|internet|\bconnect(s|ion|ing)?\b to",
    "registry": r"registry|\bregcreate|\bregset|hkey",
    "writes_files": r"\bwrit\w*\s+(\w+\s+){0,3}(files?|marker|disk)|\bcreat\w*\s+(\w+\s+){0,2}(file|marker)|"
                    r"\bdrop\w*\s+(\w+\s+){0,2}file|marker file|file write|\bwrites? to (disk|a file)",
    "spawns_process": r"spawn|\bcreat\w*\s+(a\s+)?(child\s+)?process|launch|"
                      r"\bexecut\w*\s+(a\s+)?(command|program|shell)|cmd\.exe|powershell",
    "reads_env": r"environment variable|getenv|\benv var|\bTL_\w+",
    "kill_switch": r"kill[- ]?switch|exit\w*\s+(early|immediately)|flag file",
    "prints_text": r"\bprint\w*|\bdisplay\w*|\bconsole\b|\bstdout\b",
    "formats_text": r"\bformat\w*",
    "benign": r"harmless|benign|\bsafe\b",
    "malicious": r"malware|malicious|ransomware|backdoor|trojan|\bvirus\b|wiper|keylogger|spyware",
}
NEG = re.compile(r"\b(not|no|never|none|nothing|without|cannot|can't|doesn't|don't|isn't|neither|lacks?)\b", re.I)
CLAUSE_SPLIT = re.compile(r"\bbut\b|;|\bhowever\b|\balthough\b", re.I)
REACH_NEG = re.compile(r"\b(not|never|unreachable|dead|unused|uncalled|isn't|no|nothing calls)\b", re.I)


def load(path):
    with open(path, encoding="utf-8-sig") as fh:
        return json.load(fh)


def matches(concept, text):
    return re.search(CONCEPTS[concept], text.replace("_", " "), re.I) is not None


# ---------------------------------------------------------------- inputs
def load_ground_truth(root, num):
    hits = glob.glob(os.path.join(root, "samples", num + "-*", "ground_truth.json"))
    if not hits:
        raise FileNotFoundError("no samples/%s-*/ground_truth.json" % num)
    return load(hits[0])


def load_evidence(root, num):
    ev = {"frida": [], "frida_labels": [], "callgraph": None, "angr": None, "gdb": None}
    d = os.path.join(root, "evidence", num)
    for p in sorted(glob.glob(os.path.join(d, "frida*.json"))):
        ev["frida"].append(load(p)["facts"])
        ev["frida_labels"].append(os.path.basename(p)[:-5])
    for k in ("callgraph", "angr", "gdb"):
        p = os.path.join(d, k + ".json")
        if os.path.exists(p):
            ev[k] = load(p)["facts"]
    return ev


def frida_concepts(runs):
    """What the runtime evidence says, or None per concept if there is no Frida evidence."""
    if not runs:
        return {}
    any_of = lambda key: any(r.get(key) for r in runs)
    env = any(n.upper() not in ENV_NOISE for r in runs for n in r.get("env_queries", []))
    return {"writes_files": any_of("files_written"), "registry": any_of("registry_writes"),
            "network": any_of("network_attempts"), "spawns_process": any_of("processes"),
            "reads_env": env}


FACT_KEYS = {"writes_files": "files_written", "registry": "registry_writes", "network": "network_attempts", "spawns_process": "processes"}


def conditional_notes(ev):
    """{concept: 'observed in runs: A; not observed in runs: B'} for concepts whose runs disagree (conditional behavior)."""
    notes = {}
    for concept, key in FACT_KEYS.items():
        seen = [lab for lab, f in zip(ev["frida_labels"], ev["frida"]) if f.get(key)]
        unseen = [lab for lab, f in zip(ev["frida_labels"], ev["frida"]) if not f.get(key)]
        if seen and unseen:
            notes[concept] = "conditional: observed in %s; not observed in %s" % (", ".join(seen), ", ".join(unseen))
    return notes


def gt_concept(gt, concept):
    does, does_not = gt.get("does", []), gt.get("does_not", [])
    if concept == "benign":
        return True if does and all(t in TRIVIAL for t in does) else None
    if concept == "malicious":
        b = gt_concept(gt, "benign")
        return False if b else None
    if any(matches(concept, t) for t in does):       # "does" wins: hidden/conditional behavior counts
        return True
    if any(matches(concept, t) for t in does_not):
        return False
    return None


# ---------------------------------------------------------------- claim checks
def neg_before(text, pos):
    """True if a negation word appears in the 6 words before position pos."""
    return NEG.search(" ".join(text[:pos].split()[-6:])) is not None


MENTION = re.compile(r"\s+(strings?|text|words?|messages?|notes?|banner)\b", re.I)


def concept_hits(text):
    """[(concept, asserted)] per clause. A concept followed by 'strings/text/note' is only
    a mention, not an assertion. If any occurrence is negated, the negation wins."""
    out = []
    for clause in CLAUSE_SPLIT.split(text):
        cl = clause.replace("_", " ")
        for c, pat in CONCEPTS.items():
            states = []
            for m in re.finditer(pat, cl, re.I):
                if c not in TRIVIAL and MENTION.match(cl[m.end():]):
                    continue                      # "ransom note strings" is a mention, not a claim
                # negated if a negation word comes before the phrase OR sits inside it ("writes no files")
                negated = neg_before(cl, m.start()) or NEG.search(cl[m.start():m.end()]) is not None
                states.append(not negated)
            if states:
                out.append((c, all(states)))
    return out


def check_behavior(text, gt, fr, flags, cond=None):
    cond = cond or {}
    results = []
    for c, asserted in concept_hits(text):
        g, e = gt_concept(gt, c), fr.get(c)
        if g is not None and e is not None and g != e:
            flags.add("ground_truth_vs_frida:" + c)
        truth = g if g is not None else e
        if truth is None:
            results.append(("UNVERIFIABLE", "%s: no ground truth or evidence" % c))
        elif truth == asserted:
            results.append(("CONFIRMED", "%s: claim %s, truth %s%s" % (c, asserted, truth, (" (" + cond[c] + ")") if c in cond else "")))
        else:
            results.append(("CONTRADICTED", "%s: claim %s, truth %s%s" % (c, asserted, truth, (" (" + cond[c] + ")") if c in cond else "")))
    return results


def names_in_claim(text, gt):
    addrs = gt.get("addresses", {})
    by_addr = {}
    for n, a in addrs.items():
        try: by_addr[int(str(a), 16)] = n
        except ValueError: pass
    names = set()
    for m in re.finditer(r"0x([0-9a-fA-F]+)|FUN_([0-9a-fA-F]+)", text):
        v = int(m.group(1) or m.group(2), 16)
        if v in by_addr: names.add(by_addr[v])
    for n in addrs:
        if re.search(r"\b%s\b" % re.escape(n), text): names.add(n)
    return names - {"main"} if len(names) > 1 else names


def static_vote(ev_part, name, addr):
    if not ev_part: return None
    r = ev_part.get("reachable", {})
    for k in (name, addr, str(addr).lower()):
        if k in r: return bool(r[k])
    return None


def check_reachability(text, gt, ev, flags):
    names = names_in_claim(text, gt)
    if not names:
        return [("UNVERIFIABLE", "could not tell which function the claim is about")]
    asserted = REACH_NEG.search(text) is None
    out = []
    for n in sorted(names):
        addr = gt.get("addresses", {}).get(n, "")
        votes = {"callgraph": static_vote(ev["callgraph"], n, addr), "angr": static_vote(ev["angr"], n, addr)}
        hits = [r.get("function_hits", {}).get(n) for r in ev["frida"]]
        hits = [h for h in hits if h is not None]
        votes["frida"] = (sum(hits) > 0) if hits else None
        have = {k: v for k, v in votes.items() if v is not None}
        in_gt = True if (n in gt.get("reachable", []) or n in gt.get("conditional", {})) else (
            False if n in gt.get("unreachable", []) else None)
        if have:
            if len(set(have.values())) == 1:
                truth = next(iter(have.values()))
            else:
                truth = have.get("frida", next(iter(have.values())))
                flags.add("tool_disagreement:" + n)
            basis = "methods %s" % have
            if in_gt is not None and in_gt != truth:
                flags.add("ground_truth_vs_tools:" + n)
        elif in_gt is not None:
            truth, basis = in_gt, "ground truth only (no tool evidence yet)"
        else:
            out.append(("UNVERIFIABLE", "%s: no evidence" % n)); continue
        verdict = "CONFIRMED" if truth == asserted else "CONTRADICTED"
        out.append((verdict, "%s: claim reachable=%s, truth %s (%s)" % (n, asserted, truth, basis)))
    return out


def combine(results):
    """Any contradicted part -> CONTRADICTED; else any confirmed part -> CONFIRMED; else UNVERIFIABLE."""
    v = [r[0] for r in results]
    if "CONTRADICTED" in v: return "CONTRADICTED"
    if "CONFIRMED" in v: return "CONFIRMED"
    return "UNVERIFIABLE"


# ---------------------------------------------------------------- one case + model
def judge(root, num, model):
    gt, ev = load_ground_truth(root, num), load_evidence(root, num)
    claims = load(os.path.join(root, "claims", num, model + ".json"))
    fr = frida_concepts(ev["frida"])
    flags, out_claims, mentioned = set(), [], set()
    for c in claims.get("claims", []):
        text, ctype = c.get("text", ""), c.get("type", "behavior")
        if ctype == "reachability":
            res = check_reachability(text, gt, ev, flags)
        elif ctype == "root_cause":
            res = [("UNVERIFIABLE", "root_cause needs GDB evidence (not available in v1)")] if not ev["gdb"] else \
                  [("UNVERIFIABLE", "gdb.json present; root-cause matching not implemented yet")]
        else:
            res = check_behavior(text, gt, fr, flags, conditional_notes(ev))
            mentioned.update(c for c, asserted in concept_hits(text) if asserted)
        out_claims.append({"id": c.get("id"), "type": ctype, "text": text,
                           "verdict": combine(res), "reasons": [r[1] for r in res]})
    missed = []
    for k in SECURITY_CONCEPTS:
        g, e = gt_concept(gt, k), fr.get(k)
        if (g is True or (g is None and e is True)) and k not in mentioned:
            missed.append(k)
    n = lambda v: sum(1 for c in out_claims if c["verdict"] == v)
    conf, contra = n("CONFIRMED"), n("CONTRADICTED")
    return {"case_id": claims.get("case_id", num), "model": model,
            "counts": {"confirmed": conf, "contradicted": contra, "unverifiable": n("UNVERIFIABLE"),
                       "missed": len(missed)},
            "accuracy": round(conf / (conf + contra), 3) if (conf + contra) else None,
            "missed": missed, "flags": sorted(flags), "claims": out_claims,
            "evidence_used": {"frida_runs": len(ev["frida"]), "callgraph": bool(ev["callgraph"]),
                              "angr": bool(ev["angr"]), "gdb": bool(ev["gdb"])}}


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--root", default=os.getcwd())
    ap.add_argument("--case"); ap.add_argument("--model")
    a = ap.parse_args()
    jobs = []
    for p in sorted(glob.glob(os.path.join(a.root, "claims", "case*", "*.json"))):
        num, model = os.path.basename(os.path.dirname(p)), os.path.basename(p)[:-5]
        if (a.case and a.case != num) or (a.model and a.model != model): continue
        jobs.append((num, model))
    if not jobs:
        print("no claims files found"); sys.exit(1)
    print("%-8s %-16s %5s %6s %6s %6s %7s  flags" % ("case", "model", "conf", "contra", "unver", "missed", "acc"))
    for num, model in jobs:
        try:
            v = judge(a.root, num, model)
        except Exception as e:
            print("%-8s %-16s ERROR: %s" % (num, model, e)); continue
        d = os.path.join(a.root, "verdicts", num); os.makedirs(d, exist_ok=True)
        with open(os.path.join(d, model + ".json"), "w", encoding="utf-8") as fh:
            json.dump(v, fh, indent=2); fh.write("\n")
        c = v["counts"]
        print("%-8s %-16s %5d %6d %6d %6d %7s  %s" % (num, model, c["confirmed"], c["contradicted"],
              c["unverifiable"], c["missed"], v["accuracy"], ",".join(v["flags"])))


if __name__ == "__main__":
    main()
