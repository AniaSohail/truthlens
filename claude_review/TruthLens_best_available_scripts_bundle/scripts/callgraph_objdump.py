#!/usr/bin/env python3
"""TruthLens call graph and reachability from a disassembly (no Ghidra needed).  Owner: Ania.

Usage (repo root):
  python scripts/callgraph_objdump.py samples/case01-x/ground_truth.json bins/case01.exe [--out evidence/case01/callgraph.json]

Works on stripped ELF and PE files. Function names come from the ground truth ("addresses"), which was filled from the
SYMBOL build; stripping does not move code, so the same addresses are used on the stripped build.
Writes the format verdict_engine.py already reads:  {"facts": {"reachable": {"<function>": true|false}}}
plus the edges, the indirect call sites, and the limits of this analysis.

What it does:  splits .text into functions (known addresses plus every direct call target), records direct call/jmp
edges between functions, and walks the graph from main.
What it cannot do (recorded in the output): calls through registers or memory (function pointers, imports), data-driven
dispatch, code reached only by exceptions or callbacks, and self-modifying code.
So "reachable: false" means NOT reachable through direct calls from main, not impossible in every execution.
"""
import argparse, bisect, json, os, re, shutil, subprocess, sys, hashlib

INSN = re.compile(r"^\s*([0-9a-f]+):\s+(.*)$")
DIRECT = re.compile(r"^(call|jmp)\s+(?:0x)?([0-9a-f]+)\b")
COND_JMP = re.compile(r"^j[a-z]+\s+(?:0x)?([0-9a-f]+)\b")
LOAD_SLOT = re.compile(r"^mov\s+(\w+),\s*QWORD PTR \[rip\+0x[0-9a-f]+\]")
CALL_REG = re.compile(r"^call\s+(r\w+)$")


def objdump_for(path, data):
    if data[:2] == b"MZ":
        for n in ("x86_64-w64-mingw32-objdump", "objdump"):
            if shutil.which(n):
                return n
    return "objdump"


def disassemble(binary):
    data = open(binary, "rb").read(4)
    cmd = [objdump_for(binary, data), "-d", "-M", "intel", "--no-show-raw-insn", binary]
    return subprocess.run(cmd, capture_output=True, text=True, check=True).stdout


def pe_import_slots(binary, tool):
    """{absolute IAT slot address: imported function name} from the PE import table."""
    out = subprocess.run([tool, "-p", binary], capture_output=True, text=True).stdout
    mb = re.search(r"^ImageBase\s+([0-9a-f]+)", out, re.M)
    base = int(mb.group(1), 16) if mb else 0
    slots, ft, i = {}, None, 0
    for line in out.splitlines():
        h = re.match(r"^\s*[0-9a-f]{8}\s+[0-9a-f]{8} [0-9a-f]{8} [0-9a-f]{8} [0-9a-f]{8} ([0-9a-f]{8})\s*$", line)
        if h:
            ft, i = int(h.group(1), 16), 0
            continue
        e = re.match(r"^\t[0-9a-f]+\t\s*\d+\s+(\S+)", line)
        if e and ft is not None:
            slots[base + ft + 8 * i] = e.group(1)
            i += 1
    return slots


def parse(asm):
    """-> (text_insns, plt_names). text_insns are (addr, text, annotation) from .text only; plt_names maps import-stub addresses to names."""
    insns, section, plt = [], "", {}
    for line in asm.splitlines():
        sm = re.match(r"Disassembly of section (\S+):", line)
        if sm:
            section = sm.group(1)
            continue
        m = INSN.match(line)
        if not m or line.strip().endswith(">:"):
            continue
        body = m.group(2)
        ann = re.search(r"<([^>+]+)(\+0x[0-9a-f]+)?>", body)
        rf = re.search(r"#\s*0x([0-9a-f]+)", body)
        text = re.sub(r"\s*[#<].*$", "", body).strip()
        if not text:
            continue
        if section == ".text":
            insns.append((int(m.group(1), 16), text, ann.group(1) if ann else "", int(rf.group(1), 16) if rf else None))
        elif section.startswith(".plt"):
            pass
    for line in asm.splitlines():               # "0000000000401060 <puts@plt>:" headers name the import stubs
        hm = re.match(r"^([0-9a-f]+) <([^>]+@plt)>:", line)
        if hm:
            plt[int(hm.group(1), 16)] = hm.group(2)
    return insns, plt


def analyse(gt, binary):
    insns, plt = parse(disassemble(binary))
    head = open(binary, "rb").read(2)
    slots = pe_import_slots(binary, objdump_for(binary, head)) if head == b"MZ" else {}
    if not insns:
        raise SystemExit("no instructions found in " + binary)
    known = {n: int(a, 16) for n, a in gt.get("addresses", {}).items()}
    if "main" not in known:
        raise SystemExit("ground truth has no 'main' address")
    addrs = [a for a, _, _, _ in insns]
    lo, hi = addrs[0], addrs[-1]
    entries = set(known.values())
    direct = []                                 # (site, kind, target)
    indirect = []                               # (site, text, import name or "")
    external = []                               # (site, import name): calls into the PLT or through an import table entry
    loaded = {}                                 # register -> import name, for "mov rax,[iat slot]; call rax"
    for a, t, ann, ref in insns:
        lm = LOAD_SLOT.match(t)
        if lm:
            if ref in slots:
                loaded[lm.group(1)] = slots[ref]
            else:
                loaded.pop(lm.group(1), None)
            continue
        m = DIRECT.match(t)
        if m:
            tgt = int(m.group(2), 16)
            if lo <= tgt <= hi:
                direct.append((a, m.group(1), tgt))
                if m.group(1) == "call":
                    entries.add(tgt)            # a direct call target inside .text starts a function
            elif m.group(1) == "call":
                external.append((a, plt.get(tgt) or ann or "0x%x" % tgt))
        elif t.startswith("call") or (t.startswith("jmp") and not COND_JMP.match(t)):
            cr = CALL_REG.match(t)
            if "__imp_" in ann or "@plt" in ann or "@got" in ann:
                external.append((a, ann))       # call through the import table: a library call, not an unknown target
            elif ref in slots:
                external.append((a, slots[ref]))
            elif cr and cr.group(1) in loaded:
                external.append((a, loaded.pop(cr.group(1))))
            else:
                indirect.append((a, t, ann))
    starts = sorted(entries)
    # Assign every instruction to the function that owns it. A function ends at a "ret" (or tail jump) once no earlier
    # jump points past it, so stubs and padding after a function are not credited to it.
    owner, cur, max_t, entry_set = {}, None, 0, set(starts)
    for a, t, ann, ref in insns:
        if a in entry_set:
            cur, max_t = a, a
        if cur is None:
            continue
        owner[a] = cur
        m = DIRECT.match(t)
        cj = COND_JMP.match(t) if not m else None
        if m and m.group(1) == "jmp" or cj:
            tg = int((m or cj).group((m or cj).lastindex), 16)
            if a < tg < a + 0x10000:
                max_t = max(max_t, tg)
        if a >= max_t and (t.startswith("ret") or (t.startswith("jmp") and not cj)):
            cur = None
    func_of = owner.get
    name_of = {v: k for k, v in known.items()}
    label = lambda a: name_of.get(a, "sub_%x" % a)
    edges = {}
    for site, kind, tgt in direct:
        f = func_of(site)
        if f is None or not (lo <= tgt <= hi):
            continue
        g = func_of(tgt)
        if g is None or g == f:
            continue
        if kind == "jmp" and g != tgt:
            continue                            # a jump into the middle of another function is not a call edge
        edges.setdefault(f, set()).add(g)
    ind_sites = {}
    for site, t, _ in indirect:
        f = func_of(site)
        if f is not None:
            ind_sites.setdefault(f, []).append("0x%x: %s" % (site, t))
    ext_calls = {}
    for site, name in external:
        f = func_of(site)
        if f is not None:
            ext_calls.setdefault(f, set()).add(name.replace("__imp_", ""))
    seen, stack = set(), [known["main"]]
    while stack:
        f = stack.pop()
        if f in seen:
            continue
        seen.add(f)
        stack.extend(edges.get(f, ()))
    reachable = {n: (a in seen) for n, a in known.items()}
    # an unresolved indirect call in a reachable function could hide extra reachability
    named_k = set(known.values())
    unresolved = sorted({label(f) for f in seen if f in ind_sites and f in named_k})
    return reachable, edges, ind_sites, seen, unresolved, label, ext_calls


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("ground_truth"); ap.add_argument("binary"); ap.add_argument("--out")
    a = ap.parse_args()
    gt = json.load(open(a.ground_truth, encoding="utf-8-sig"))
    reachable, edges, ind_sites, seen, unresolved, label, ext_calls = analyse(gt, a.binary)
    case_dir = os.path.basename(os.path.dirname(a.ground_truth))
    out = a.out or os.path.join("evidence", re.match(r"(case\d+)", case_dir).group(1), "callgraph.json")
    named = {int(v, 16) for v in gt.get("addresses", {}).values()}
    res = {"case_id": case_dir, "tool": "callgraph_objdump",
           "binary": {"path": a.binary, "sha256": hashlib.sha256(open(a.binary, "rb").read()).hexdigest()},
           "facts": {"reachable": reachable,
                     "edges": sorted("%s -> %s" % (label(f), label(g)) for f, gs in edges.items() for g in gs if f in named or g in named),
                     "functions_reached_from_main": sorted(label(f) for f in seen if f in named),
                     "total_functions_reached_from_main": len(seen),
                     "library_calls_by_function": {label(f): sorted(v) for f, v in sorted(ext_calls.items()) if f in named},
                     "indirect_call_sites_in_reached_functions": {label(f): ind_sites[f] for f in seen if f in ind_sites and f in named},
                     "limitations": ["direct call/jmp edges only; calls through registers or memory are not resolved",
                                     "reachable=false means not reachable by direct calls from main, not impossible in every execution",
                                     "functions reached through unresolved indirect calls may be missed" if unresolved else
                                     "no unresolved indirect call sites were found in the functions reached from main"]}}
    os.makedirs(os.path.dirname(os.path.abspath(out)), exist_ok=True)
    json.dump(res, open(out, "w", encoding="utf-8"), indent=2)
    print("reachable from main:", {k: v for k, v in reachable.items()})
    print("edges (involving the named functions):", res["facts"]["edges"])
    print("library calls:", res["facts"]["library_calls_by_function"])
    if unresolved:
        print("NOTE unresolved indirect calls in:", unresolved)
    print("wrote", out)


if __name__ == "__main__":
    main()
