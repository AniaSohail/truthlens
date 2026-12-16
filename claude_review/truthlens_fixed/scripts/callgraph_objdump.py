#!/usr/bin/env python3
"""TruthLens call graph and reachability from a disassembly (no Ghidra needed).  Owner: Ania.

Usage (repo root):
  python scripts/callgraph_objdump.py samples/case01-x/ground_truth.json bins/case01.exe [--out evidence/case01/callgraph.json]

Works on stripped x86-64 ELF and PE files. Function names come from the ground truth ("addresses"), which was filled from the
SYMBOL build; stripping does not move code, so the same addresses are used on the stripped build. Run it on the STRIPPED build:
a symbol build contains the function addresses in its symbol and debug tables, which makes every function look "address-taken".

What it does:  splits .text into functions (known addresses plus every direct call target), records direct call/jmp edges
between functions, and walks the graph from main.

Reachability is TRI-STATE for every named function:
  true   reached from main by direct calls
  false  not reached by direct calls AND no unresolved indirect call could reach it (see below)
  null   not reached by direct calls, but an unresolved indirect call exists in a function reached from main AND the
         function's address is referenced somewhere (code or data), or that could not be checked. UNKNOWN, not "no".

How "could an indirect call reach it" is decided: an indirect call (call rax, call [rax+8], ...) can only land on a function whose
address exists somewhere as a value. So for a function that is not directly reached, when unresolved indirect calls exist in the
reached code, the script checks whether the function's address is referenced
  - in code: an instruction that uses the address as a value (lea reg,[rip+X] / mov reg, imm / push imm), and
  - in data: the 8-byte address appears in .data/.rdata/.rodata/.init_array/... (function-pointer tables, vtables).
If neither is found the result stays false (and says why). If the binary is a PIE ELF, data pointers are stored as relocations and
cannot be checked, so the result is null.

Output (evidence/<case>/callgraph.json), compatible with verdict_engine.py:
  facts.reachable            {fn: true|false}   DEFINITE answers only; unknown functions are left out so that
                             verdict_engine.static_vote() casts no vote for them (it turns a null into False)
  facts.reachability         {fn: true|false|null}   the full tri-state answer
  facts.reachability_basis   {fn: text}   why
  facts.reachable_unknown    [fn, ...]

What it cannot do (also written into the output): calls through registers or memory that resolve to an import are named, but
other indirect calls are not followed; targets chosen by GetProcAddress/dlsym by name, computed addresses, exception handlers,
TLS callbacks and code started by the C runtime before main are outside this analysis. false means "no path was found by this
method", not "impossible in every execution".
"""
import argparse, hashlib, json, os, re, shutil, struct, subprocess

INSN = re.compile(r"^\s*([0-9a-f]+):\s+(.*)$")
DIRECT = re.compile(r"^(call|jmp)\s+(?:0x)?([0-9a-f]+)\b")
COND_JMP = re.compile(r"^j[a-z]+\s+(?:0x)?([0-9a-f]+)\b")
LOAD_SLOT = re.compile(r"^mov\s+(\w+),\s*QWORD PTR \[rip\+0x[0-9a-f]+\]")
CALL_REG = re.compile(r"^call\s+(r\w+)$")
ADDR_OK = re.compile(r"(0[xX])?[0-9a-fA-F]+")
DATA_SECTIONS = {".data", ".rdata", ".rodata", ".data.rel.ro", ".init_array", ".fini_array", ".ctors", ".dtors"}


def objdump_for(path, data):
    if data[:2] == b"MZ":
        for n in ("x86_64-w64-mingw32-objdump", "objdump"):
            if shutil.which(n):
                return n
    return "objdump"


def binary_kind(binary):
    head = open(binary, "rb").read(20)
    if head[:2] == b"MZ":
        return "pe"
    if head[:4] == b"\x7fELF":
        return "elf-pie" if int.from_bytes(head[16:18], "little") == 3 else "elf-exec"
    return "other"


def disassemble(binary):
    cmd = [objdump_for(binary, open(binary, "rb").read(4)), "-d", "-M", "intel", "--no-show-raw-insn", binary]
    return subprocess.run(cmd, capture_output=True, text=True, check=True).stdout


def data_slices(binary):
    """[(section, file offset, size)] of the data sections where function pointers can live; [] if they cannot be listed."""
    tool = objdump_for(binary, open(binary, "rb").read(4))
    out = subprocess.run([tool, "-h", binary], capture_output=True, text=True).stdout
    slices = []
    for m in re.finditer(r"^\s*\d+\s+(\S+)\s+([0-9a-f]+)\s+[0-9a-f]+\s+[0-9a-f]+\s+([0-9a-f]+)\s+2\*\*", out, re.M):
        if m.group(1) in DATA_SECTIONS:
            slices.append((m.group(1), int(m.group(3), 16), int(m.group(2), 16)))
    return slices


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
    """-> (text_insns, plt_names). text_insns are (addr, text, annotation, referenced address) from .text only; plt_names maps import-stub addresses to names."""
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
        rf = re.search(r"#\s*(?:0x)?([0-9a-f]+)", body)      # objdump prints "# 0x140001480" for PE and "# 401136 <name>" for ELF
        text = re.sub(r"\s*[#<].*$", "", body).strip()
        if text and section == ".text":
            insns.append((int(m.group(1), 16), text, ann.group(1) if ann else "", int(rf.group(1), 16) if rf else None))
    for line in asm.splitlines():               # "0000000000401060 <puts@plt>:" headers name the import stubs
        hm = re.match(r"^([0-9a-f]+) <([^>]+@plt)>:", line)
        if hm:
            plt[int(hm.group(1), 16)] = hm.group(2)
    return insns, plt


def load_known(gt, gt_path):
    """Validated {function: address}. Stops with a clear message if an address is missing, unfilled (0xFILL_IN), or not hexadecimal."""
    addrs = gt.get("addresses", {})
    bad = {n: a for n, a in addrs.items() if not ADDR_OK.fullmatch(str(a).strip())}
    if bad:
        raise SystemExit(
            "ERROR: %s has function addresses that are not filled in or not hexadecimal:\n  %s\n"
            "The addresses must be copied from the SYMBOL build first, for example:\n"
            "  bash scripts/build_case.sh <caseNN>\n"
            "  python scripts/fill_addresses.py %s bins/<caseNN>_sym.exe" % (gt_path, "\n  ".join("%s = %r" % kv for kv in bad.items()), gt_path))
    if "main" not in addrs:
        raise SystemExit("ERROR: %s has no 'main' in \"addresses\". Reachability is measured from main, so it must be listed." % gt_path)
    return {n: int(str(a).strip(), 16) for n, a in addrs.items()}


def address_taken(target, insns, binary, kind, slices):
    """{'in_code': bool, 'in_data': True|False|None}. in_data is None when the data cannot be checked reliably (PIE ELF, no section list)."""
    pat = re.compile(r"\b0x%x\b" % target, re.I)
    in_code = False
    for a, t, ann, ref in insns:
        if DIRECT.match(t) or COND_JMP.match(t):
            continue                            # a direct call or jump is an edge, not an address being taken
        if ref == target or pat.search(t):
            in_code = True
            break
    if kind == "elf-pie" or not slices:
        return {"in_code": in_code, "in_data": None}
    blob, needle = open(binary, "rb").read(), struct.pack("<Q", target)
    return {"in_code": in_code, "in_data": any(blob.find(needle, off, off + size) != -1 for _, off, size in slices)}


def analyse(gt, binary, gt_path="ground_truth.json"):
    known = load_known(gt, gt_path)
    insns, plt = parse(disassemble(binary))
    if not insns:
        raise SystemExit("no instructions found in " + binary)
    kind = binary_kind(binary)
    slots = pe_import_slots(binary, objdump_for(binary, open(binary, "rb").read(2))) if kind == "pe" else {}
    addrs = [a for a, _, _, _ in insns]
    lo, hi = addrs[0], addrs[-1]
    entries = set(known.values())
    direct, indirect, external = [], [], []     # (site, kind, target) / (site, text, annotation) / (site, import name)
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
    # Assign every instruction to the function that owns it. A function ends at a "ret" (or tail jump) once no earlier jump
    # points past it, so stubs and padding after a function are not credited to it.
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
    for site, k, tgt in direct:
        f, g = func_of(site), func_of(tgt)
        if f is None or g is None or g == f:
            continue
        if k == "jmp" and g != tgt:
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
    reached_ind = {f: v for f, v in ind_sites.items() if f in seen}        # ANY reached function, not only the named ones
    n_unres = sum(len(v) for v in reached_ind.values())
    slices = data_slices(binary) if kind != "elf-pie" else []
    tri, basis, taken = {}, {}, {}
    for name, addr in known.items():
        if addr in seen:
            tri[name], basis[name] = True, "direct-call path from main"
        elif n_unres == 0:
            tri[name], basis[name] = False, "no direct path from main, and none of the %d function(s) reached from main contains an unresolved indirect call" % len(seen)
        else:
            at = address_taken(addr, insns, binary, kind, slices)
            taken[name] = at
            if not at["in_code"] and at["in_data"] is False:
                tri[name] = False
                basis[name] = ("no direct path from main. %d unresolved indirect call site(s) exist in reached functions, but this function's address is "
                               "never used as a value in code or stored in a data section, so an indirect call cannot reach it by address" % n_unres)
            else:
                tri[name] = None
                why = ("its address is used as a value in code" if at["in_code"] else
                       "its address is stored in a data section" if at["in_data"] else
                       "the data sections could not be checked (%s)" % ("PIE binary: pointers are relocations" if kind == "elf-pie" else "no section list"))
                basis[name] = "UNKNOWN. No direct path from main, but %d unresolved indirect call site(s) exist in reached functions and %s." % (n_unres, why)
    return {"tri": tri, "basis": basis, "taken": taken, "edges": edges, "ind_sites": ind_sites, "reached_ind": reached_ind, "seen": seen,
            "label": label, "ext_calls": ext_calls, "kind": kind, "known": known, "n_unresolved": n_unres}


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("ground_truth"); ap.add_argument("binary"); ap.add_argument("--out")
    a = ap.parse_args()
    gt = json.load(open(a.ground_truth, encoding="utf-8-sig"))
    r = analyse(gt, a.binary, a.ground_truth)
    label, seen, edges, tri = r["label"], r["seen"], r["edges"], r["tri"]
    named = set(r["known"].values())
    case_dir = os.path.basename(os.path.dirname(os.path.abspath(a.ground_truth)))
    out = a.out or os.path.join("evidence", re.match(r"(case\d+)", case_dir).group(1), "callgraph.json")
    unknown = sorted(n for n, v in tri.items() if v is None)
    limits = ["direct call/jmp edges only; calls through registers or memory are followed only when they resolve to an import",
              "false means no path was found by this method, not impossible in every execution",
              "code started by the C runtime before main, TLS callbacks, exception handlers, and targets picked by GetProcAddress/dlsym by name are not analysed"]
    limits.append("%d unresolved indirect call site(s) exist in functions reached from main; functions marked null (unknown) may be reachable through them" % r["n_unresolved"]
                  if r["n_unresolved"] else "no unresolved indirect call sites were found in the functions reached from main")
    res = {"case_id": case_dir, "tool": "callgraph_objdump", "binary_kind": r["kind"],
           "binary": {"path": a.binary, "sha256": hashlib.sha256(open(a.binary, "rb").read()).hexdigest()},
           "facts": {"reachable": {n: v for n, v in tri.items() if v is not None},
                     "reachability": tri, "reachability_basis": r["basis"], "reachable_unknown": unknown,
                     "address_taken": {n: v for n, v in r["taken"].items()},
                     "edges": sorted("%s -> %s" % (label(f), label(g)) for f, gs in edges.items() for g in gs if f in named or g in named),
                     "functions_reached_from_main": sorted(label(f) for f in seen if f in named),
                     "total_functions_reached_from_main": len(seen),
                     "library_calls_by_function": {label(f): sorted(v) for f, v in sorted(r["ext_calls"].items()) if f in named},
                     "indirect_call_sites_in_reached_functions": {label(f): v for f, v in r["reached_ind"].items()},
                     "unresolved_indirect_call_site_count": r["n_unresolved"],
                     "limitations": limits}}
    os.makedirs(os.path.dirname(os.path.abspath(out)), exist_ok=True)
    json.dump(res, open(out, "w", encoding="utf-8"), indent=2)
    print("reachability (true / false / null=unknown):", tri)
    for n in unknown:
        print("UNKNOWN %s: %s" % (n, r["basis"][n]))
    print("edges (involving the named functions):", res["facts"]["edges"])
    print("library calls:", res["facts"]["library_calls_by_function"])
    print("wrote", out)


if __name__ == "__main__":
    main()
