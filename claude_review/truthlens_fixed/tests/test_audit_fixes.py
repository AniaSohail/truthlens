#!/usr/bin/env python3
"""Targeted tests for the four audit fixes.  Self-contained: builds its own small test programs in a temp folder.

These are NOT your TruthLens samples. Nothing here touches your repository.

Usage:
  python tests/test_audit_fixes.py [--support DIR] [--old DIR]
    --support  folder with correlate.py, verdict_engine.py and frida_run.py   (default: ../support, copies of the earlier delivery)
    --old      folder with the PREVIOUS callgraph_objdump.py / capability_assess.py, for before-and-after checks
               (default: ../previous)
Needs: python3, gcc, binutils (objdump, nm, strip).  Optional: frida (real failed-run test), x86_64-w64-mingw32-gcc (PE test).
Tests that need an optional tool are reported as SKIP, never as PASS.
"""
import argparse, importlib.util, json, os, shutil, subprocess, sys, tempfile

HERE = os.path.dirname(os.path.abspath(__file__))
ap = argparse.ArgumentParser()
def first_existing(*paths):
    return next((p for p in paths if os.path.isdir(p)), paths[0])


ap.add_argument("--support", default=first_existing(os.path.join(HERE, "..", "support"), os.path.join(HERE, "..", "..", "truthlens_final", "scripts")))
ap.add_argument("--old", default=first_existing(os.path.join(HERE, "..", "previous"), os.path.join(HERE, "..", "..", "truthlens_final", "scripts")))
args = ap.parse_args()
FIXED = os.path.abspath(os.path.join(HERE, "..", "scripts"))
SUPPORT = os.path.abspath(args.support)
OLD = os.path.abspath(args.old or args.support)
sys.path.insert(0, SUPPORT)
sys.path.insert(0, FIXED)

OK, BAD, SKIPPED = [], [], []


def check(name, cond, detail=""):
    print(("PASS  " if cond else "FAIL  ") + name + ("" if cond else "  -- " + str(detail)))
    (OK if cond else BAD).append(name)


def skip(name, why):
    print("SKIP  %s  -- %s" % (name, why)); SKIPPED.append(name)


def load_mod(path, name):
    spec = importlib.util.spec_from_file_location(name, path)
    m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m)
    return m


def run(*cmd, **kw):
    env = dict(os.environ, PYTHONPATH=SUPPORT + os.pathsep + os.environ.get("PYTHONPATH", ""))   # correlate.py lives next to these scripts in a real repo
    return subprocess.run(list(cmd), capture_output=True, text=True, env=env, **kw)


def build(work, name, src, flags=(), cc="gcc", strip="strip", ext=""):
    c = os.path.join(work, name + ".c"); open(c, "w").write(src)
    sym = os.path.join(work, name + "_sym" + ext)
    r = run(cc, "-g", "-O0", *flags, "-o", sym, c)
    if r.returncode:
        raise SystemExit("compile failed for %s:\n%s" % (name, r.stderr))
    out = os.path.join(work, name + ext); shutil.copy(sym, out); run(strip, out)
    return sym, out


def addresses(sym, names, nm="nm"):
    out = run(nm, sym).stdout
    syms = {l.split()[2]: "0x%X" % int(l.split()[0], 16) for l in out.splitlines() if len(l.split()) == 3 and l.split()[1] in "Tt"}
    return {n: syms[n] for n in names}


def callgraph(script_dir, gt_path, binary, out):
    r = run(sys.executable, os.path.join(script_dir, "callgraph_objdump.py"), gt_path, binary, "--out", out)
    return r, (json.load(open(out)) if os.path.exists(out) and r.returncode == 0 else None)


def write_gt(work, case_id, addrs, **extra):
    d = os.path.join(work, "samples", case_id); os.makedirs(d, exist_ok=True)
    p = os.path.join(d, "ground_truth.json"); json.dump(dict({"addresses": addrs}, **extra), open(p, "w"), indent=1)
    return p


TMP = tempfile.mkdtemp(prefix="tl_audit_")
print("Linux test programs written for these tests; NOT your TruthLens binaries. Work folder:", TMP, "\n")

# ------------------------------------------------------------------ FIX 3: unfilled addresses
print("== Fix 3: clear error for 0xFILL_IN addresses")
w = os.path.join(TMP, "t3"); os.makedirs(w)
sym, binary = build(w, "plain", '#include <stdio.h>\nvoid f(void){puts("f");}\nint main(void){puts("x");return 0;}\n', ("-no-pie",))
gt_bad = write_gt(w, "case91-bad", {"main": "0xFILL_IN", "f": "0xFILL_IN"})
r = run(sys.executable, os.path.join(FIXED, "callgraph_objdump.py"), gt_bad, binary)
check("callgraph: exits with an error", r.returncode != 0)
check("callgraph: message names the problem and the address", "not filled in" in r.stderr and "0xFILL_IN" in r.stderr, r.stderr[-300:])
check("callgraph: message tells how to fix it", "build_case.sh" in r.stderr or "fill_addresses.py" in r.stderr)
check("callgraph: no Python traceback", "Traceback" not in r.stderr, r.stderr[-300:])
gt_nomain = write_gt(w, "case92-nomain", {"f": "0x401000"})
r = run(sys.executable, os.path.join(FIXED, "callgraph_objdump.py"), gt_nomain, binary)
check("callgraph: missing main gives a clear error", r.returncode != 0 and "no 'main'" in r.stderr and "Traceback" not in r.stderr, r.stderr[-200:])


def mini_repo(base, num, case_id, gt, caps, bin_src=None):
    root = os.path.join(base, num); os.makedirs(os.path.join(root, "bins")); os.makedirs(os.path.join(root, "docs", "jobs"))
    os.makedirs(os.path.join(root, "evidence", num))
    d = os.path.join(root, "samples", case_id); os.makedirs(d)
    json.dump(gt, open(os.path.join(d, "ground_truth.json"), "w")); json.dump({"capabilities": caps}, open(os.path.join(d, "capabilities.json"), "w"))
    if bin_src:
        shutil.copy(bin_src, os.path.join(root, "bins", num))
    return root


root = mini_repo(w, "case93", "case93-fill", {"addresses": {"main": "0x401000", "fn": "0xFILL_IN"}},
                 [{"capability": "x", "function": "fn", "api_evidence": ["fopen"], "runtime_fact": "files_written"}])
r = run(sys.executable, os.path.join(FIXED, "capability_assess.py"), "--root", root)
check("capability_assess: exits non-zero on an unfilled address", r.returncode == 1, r.returncode)
check("capability_assess: message names the function and the problem", "not filled in" in r.stdout and "'fn'" in r.stdout, r.stdout[-300:])
check("capability_assess: no traceback and no assessment file written", "Traceback" not in r.stderr and not os.path.exists(os.path.join(root, "assessment", "case93.json")), r.stderr[-200:])
root = mini_repo(w, "case94", "case94-missing", {"addresses": {"main": "0x401000"}}, [{"capability": "x", "function": "ghost"}])
r = run(sys.executable, os.path.join(FIXED, "capability_assess.py"), "--root", root)
check("capability_assess: a function missing from the ground truth is an error", r.returncode == 1 and "not in" in r.stdout, r.stdout[-200:])

# ------------------------------------------------------------------ FIX 2: unknown reachability
print("\n== Fix 2: unresolved indirect calls give unknown (null), not false")
w = os.path.join(TMP, "t2"); os.makedirs(w)
FP = ('#include <stdio.h>\nvoid hidden(void){puts("hidden ran");}\nvoid never_used(void){puts("never");}\n'
      'void (*table[1])(void) = { hidden };\nint main(int argc,char**argv){puts("start");if(argc>0)table[0]();return 0;}\n')
sym, binary = build(w, "fp", FP, ("-no-pie",))
a = addresses(sym, ["main", "hidden", "never_used"])
gt = write_gt(w, "case96-fp", a)
r, res = callgraph(FIXED, gt, binary, os.path.join(w, "fp.json"))
f = res["facts"]
ran = run(binary).stdout
check("the program really runs 'hidden' through the pointer table", "hidden ran" in ran, ran)
check("function called through a pointer table -> reachability null (unknown)", f["reachability"]["hidden"] is None, f["reachability"])
check("... and it is listed in reachable_unknown with an explanation", f["reachable_unknown"] == ["hidden"] and "UNKNOWN" in f["reachability_basis"]["hidden"])
check("... and it is NOT in the legacy 'reachable' map (so verdict_engine casts no vote)", "hidden" not in f["reachable"], f["reachable"])
check("function whose address is never taken stays false, with the reason", f["reachability"]["never_used"] is False and "never used as a value" in f["reachability_basis"]["never_used"], f["reachability_basis"].get("never_used"))
check("main is true", f["reachability"]["main"] is True)
check("unresolved indirect call sites are reported", f["unresolved_indirect_call_site_count"] >= 1)
ve = load_mod(os.path.join(SUPPORT, "verdict_engine.py"), "ve_support")
check("verdict_engine.static_vote gives no vote for the unknown function", ve.static_vote(f, "hidden", a["hidden"]) is None)
check("verdict_engine.static_vote still votes false for the proven-unreachable function", ve.static_vote(f, "never_used", a["never_used"]) is False)
if os.path.exists(os.path.join(OLD, "callgraph_objdump.py")):
    r_old, res_old = callgraph(OLD, gt, binary, os.path.join(w, "fp_old.json"))
    check("BEFORE the fix: the old script said reachable=false for the function that really ran", res_old and res_old["facts"]["reachable"]["hidden"] is False, res_old and res_old["facts"]["reachable"])
else:
    skip("before/after for call graph", "previous script not found (use --old)")

DEAD = '#include <stdio.h>\nvoid dead(void){puts("dead");}\nint main(void){puts("x");return 0;}\n'
sym, binary = build(w, "dead", DEAD, ("-no-pie",))
a = addresses(sym, ["main", "dead"]); gt = write_gt(w, "case97-dead", a)
r, res = callgraph(FIXED, gt, binary, os.path.join(w, "dead.json"))
check("control: dead function with no indirect calls anywhere -> false", res["facts"]["reachability"]["dead"] is False and "none of the" in res["facts"]["reachability_basis"]["dead"], res and res["facts"]["reachability_basis"])

sym, binary = build(w, "fp_pie", FP, ("-fPIE", "-pie"))
a = addresses(sym, ["main", "hidden", "never_used"]); gt = write_gt(w, "case98-pie", a)
r, res = callgraph(FIXED, gt, binary, os.path.join(w, "pie.json"))
check("PIE ELF: data pointers cannot be checked, so both unreached functions are unknown (conservative)",
      res["facts"]["reachability"]["hidden"] is None and res["facts"]["reachability"]["never_used"] is None and "PIE" in res["facts"]["reachability_basis"]["never_used"],
      res and res["facts"]["reachability"])

if shutil.which("x86_64-w64-mingw32-gcc") and shutil.which("x86_64-w64-mingw32-nm"):
    PE = ('#include <stdio.h>\nvoid taken_fn(void){puts("taken");}\nvoid dead_fn(void){puts("dead");}\nvoid (*tbl[1])(void) = { taken_fn };\n'
          'int main(int argc,char**argv){char b[64];snprintf(b,sizeof b,"%d",argc);puts(b);if(argc>5)tbl[0]();return 0;}\n')
    sym, binary = build(w, "pe_ptr", PE, (), "x86_64-w64-mingw32-gcc", "x86_64-w64-mingw32-strip", ".exe")
    a = addresses(sym, ["main", "taken_fn", "dead_fn"], "x86_64-w64-mingw32-nm"); gt = write_gt(w, "case99-pe", a)
    r, res = callgraph(FIXED, gt, binary, os.path.join(w, "pe.json"))
    t = res["facts"]["reachability"] if res else {}
    check("PE (built with mingw, static analysis only): function in a pointer table -> unknown", t.get("taken_fn") is None, t)
    check("PE: function whose address is never taken -> false", t.get("dead_fn") is False, res and res["facts"]["reachability_basis"])
    check("PE: main is true", t.get("main") is True)
else:
    skip("PE tests", "x86_64-w64-mingw32-gcc / nm not installed")

# ------------------------------------------------------------------ FIX 4: exact API names
print("\n== Fix 4: api_evidence is matched by exact name")
w = os.path.join(TMP, "t4"); os.makedirs(w)
ca_new = load_mod(os.path.join(FIXED, "capability_assess.py"), "ca_new")
ca_old = load_mod(os.path.join(OLD, "capability_assess.py"), "ca_old") if os.path.exists(os.path.join(OLD, "capability_assess.py")) else None


def states_for(mod, api_list, tag):
    gt = {"addresses": {"main": "0x401000", "f": "0x401100"}}
    root = mini_repo(w, "case90" + tag, "case90%s-api" % tag, gt, [])
    cg = {"facts": {"reachable": {"f": True}, "library_calls_by_function": {"f": ["popen@plt", "fopen@plt", "CreateFileW"]}}}
    json.dump(cg, open(os.path.join(root, "evidence", "case90" + tag, "callgraph.json"), "w"))
    return mod.assess(root, "case90" + tag, "case90%s-api" % tag, gt, [{"capability": "c", "function": "f", "api_evidence": api_list}])[0]


for tag, api, expect in [("a", ["open"], False), ("b", ["fopen"], True), ("c", ["CreateFileA"], False), ("d", ["createfilew"], True), ("e", ["popen"], True), ("f", ["pope"], False)]:
    st = states_for(ca_new, api, tag)["states"]
    check("api_evidence %-14s -> implemented=%s" % (api, expect), ("implemented" in st) == expect, st)
if ca_old:
    check("BEFORE the fix: 'open' wrongly matched popen/fopen (implemented)", "implemented" in states_for(ca_old, ["open"], "g")["states"])

# ------------------------------------------------------------------ FIX 1: failed Frida runs
print("\n== Fix 1: failed Frida runs are not negative evidence")
SLEEPY = ('#include <stdio.h>\n#include <unistd.h>\nstatic void do_write(void){FILE*f=fopen("/tmp/tl_audit_sleepy.txt","w");if(f){fputs("x",f);fclose(f);}}\n'
          'int main(void){puts("start");usleep(1500000);do_write();puts("done");return 0;}\n')
w = os.path.join(TMP, "t1"); os.makedirs(w)
sym, binary = build(w, "sleepy", SLEEPY, ("-no-pie",))
a = addresses(sym, ["main", "do_write"])
caps = [{"capability": "marker write", "function": "do_write", "indicators": ["tl_audit_sleepy"], "api_evidence": ["fopen", "fwrite"], "runtime_fact": "files_written"}]
root = mini_repo(w, "case95", "case95-sleepy", {"addresses": a}, caps, binary)
gtp = os.path.join(root, "samples", "case95-sleepy", "ground_truth.json")
callgraph(FIXED, gtp, os.path.join(root, "bins", "case95"), os.path.join(root, "evidence", "case95", "callgraph.json"))
MARK = "/tmp/tl_audit_sleepy.txt"
jobs = {"ok": {"timeout": 10, "env": {"TL_RUN": "normal"}, "hook_addresses": a},
        "late": {"timeout": 0.6, "env": {"TL_RUN": "slow"}, "hook_addresses": a},
        "nohook": {"timeout": 10, "env": {"TL_RUN": "badhook"}, "hook_addresses": dict(a, do_write="0x1")}}
real = importlib.util.find_spec("frida") is not None
if real:
    fr = load_mod(os.path.join(SUPPORT, "frida_run.py"), "fr_support")
    for name, extra in jobs.items():
        job = dict({"job_id": "case95-" + name, "case_id": "case95-sleepy", "binary": "bins/case95", "pre_delete_files": [MARK], "expect_paths": [MARK],
                    "output_name": "frida_%s.json" % name}, **extra)
        json.dump(job, open(os.path.join(root, "docs", "jobs", "case95-%s.json" % name), "w"))
        fr.run_job(job, root)
    ev = {n: json.load(open(os.path.join(root, "evidence", "case95", "frida_%s.json" % n)))["facts"] for n in jobs}
    print("   (real Frida runs on this machine)")
    check("run 'ok' really completed and wrote the file", not ev["ok"]["timed_out"] and ev["ok"]["paths_exist"][MARK] and ev["ok"]["function_hits"]["do_write"] == 1)
    check("run 'late' really timed out", ev["late"]["timed_out"] is True)
    check("run 'nohook' really has a hook error and the function was missed", bool(ev["nohook"]["hook_errors"]) and ev["nohook"]["function_hits"]["do_write"] == 0)
else:
    skip("real failed Frida runs", "frida not installed; using SYNTHETIC evidence files written by hand instead")
    base = {"files_written": [], "function_hits": {"main": 1, "do_write": 0}, "hook_errors": [], "timed_out": False}
    syn = {"ok": dict(base, files_written=[MARK], function_hits={"main": 1, "do_write": 1}), "late": dict(base, timed_out=True),
           "nohook": dict(base, files_written=[MARK], hook_errors=[{"name": "do_write", "err": "could not attach"}])}
    for name, facts in syn.items():
        json.dump({"case_id": "case95-sleepy", "tool": "frida", "job_id": "case95-" + name, "facts": facts}, open(os.path.join(root, "evidence", "case95", "frida_%s.json" % name), "w"))
        json.dump({"job_id": "case95-" + name, "env": jobs[name]["env"]}, open(os.path.join(root, "docs", "jobs", "case95-%s.json" % name), "w"))

rec = ca_new.assess(root, "case95", "case95-sleepy", {"addresses": a}, caps)[0]
st = rec["states"]
byrun = {p["run"]: p for p in rec["runs"]}
check("NEW: observed is kept (positive evidence from the valid run)", "observed" in st, st)
check("NEW: NOT labelled conditional (the other two runs are invalid)", "conditional" not in st, st)
check("NEW: NOT labelled dormant", "dormant_in_analysed_path" not in st, st)
check("NEW: the timed-out run is excluded from negative evidence, with the reason", byrun["frida_late"]["valid_for_negative_evidence"] is False and "timed out" in " ".join(byrun["frida_late"]["problems"]), byrun["frida_late"])
check("NEW: the hook-error run is excluded, with the reason", byrun["frida_nohook"]["valid_for_negative_evidence"] is False and "hook" in " ".join(byrun["frida_nohook"]["problems"]), byrun["frida_nohook"])
check("NEW: the valid run is counted as observed", byrun["frida_ok"]["counted_as"] == "observed")
check("NEW: limitations say conditionality could not be assessed", any("could not be assessed" in x for x in rec["limitations"]), rec["limitations"])
if ca_old:
    old = ca_old.assess(root, "case95", "case95-sleepy", {"addresses": a}, caps)[0]
    check("BEFORE the fix: the same evidence was labelled conditional (false conclusion)", "conditional" in old["states"], old["states"])

# only invalid runs -> unverified, never dormant
for n in ("ok",):
    os.rename(os.path.join(root, "evidence", "case95", "frida_%s.json" % n), os.path.join(TMP, "frida_ok.hold"))
rec2 = ca_new.assess(root, "case95", "case95-sleepy", {"addresses": a}, caps)[0]
check("NEW: only invalid runs and nothing observed -> unverified", "unverified" in rec2["states"], rec2["states"])
check("NEW: ... and NOT dormant (absence cannot be concluded)", "dormant_in_analysed_path" not in rec2["states"], rec2["states"])
check("NEW: the reason given is the invalid runs, not an untried trigger", "every run is invalid" in rec2["basis"].get("unverified", ""), rec2["basis"])
if ca_old:
    old2 = ca_old.assess(root, "case95", "case95-sleepy", {"addresses": a}, caps)[0]
    check("BEFORE the fix (direct path known): unverified, but blamed on 'trigger not tried?', not on the invalid runs", "trigger not tried" in old2["basis"].get("unverified", ""), old2["basis"])
    # same invalid-only evidence when the call graph says "no path" (synthetic call graph value): the old script concluded dormant
    cgp = os.path.join(root, "evidence", "case95", "callgraph.json"); cg_keep = open(cgp).read()
    json.dump({"facts": {"reachable": {"do_write": False}, "library_calls_by_function": {"do_write": ["fopen@plt", "fwrite@plt"]}}}, open(cgp, "w"))
    old3 = ca_old.assess(root, "case95", "case95-sleepy", {"addresses": a}, caps)[0]
    new3 = ca_new.assess(root, "case95", "case95-sleepy", {"addresses": a}, caps)[0]
    check("BEFORE the fix (no path, synthetic call graph): invalid runs alone produced 'dormant_in_analysed_path'", "dormant_in_analysed_path" in old3["states"], old3["states"])
    check("NEW (same evidence): unverified, not dormant", "unverified" in new3["states"] and "dormant_in_analysed_path" not in new3["states"], new3["states"])
    open(cgp, "w").write(cg_keep)

# a valid negative run must still work (kill-switch style): ok vs a clean run that really did not write
shutil.move(os.path.join(TMP, "frida_ok.hold"), os.path.join(root, "evidence", "case95", "frida_ok.json"))
os.remove(os.path.join(root, "evidence", "case95", "frida_late.json")); os.remove(os.path.join(root, "evidence", "case95", "frida_nohook.json"))
clean_off = {"case_id": "case95-sleepy", "tool": "frida", "job_id": "case95-off", "facts": {"files_written": [], "function_hits": {"main": 1, "do_write": 0}, "hook_errors": [], "timed_out": False}}
json.dump(clean_off, open(os.path.join(root, "evidence", "case95", "frida_off.json"), "w"))
json.dump({"job_id": "case95-off", "env": {"TL_RUN": "off"}}, open(os.path.join(root, "docs", "jobs", "case95-off.json"), "w"))
rec3 = ca_new.assess(root, "case95", "case95-sleepy", {"addresses": a}, caps)[0]
check("REGRESSION: a VALID run without the behavior still gives conditional, with the trigger", "conditional" in rec3["states"] and "TL_RUN" in rec3["trigger"], (rec3["states"], rec3["trigger"]))

shutil.rmtree(TMP, ignore_errors=True)
print("\n%d passed, %d failed, %d skipped" % (len(OK), len(BAD), len(SKIPPED)))
for n in BAD:
    print("  FAILED:", n)
sys.exit(1 if BAD else 0)
