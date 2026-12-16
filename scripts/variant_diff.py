#!/usr/bin/env python3
"""
variant_diff.py - Binary Build-Variant Differential Analysis (TruthLens)

Compares two builds of the SAME program (named "_sym" build vs stripped build)
and reports what a reverse engineer can see in one but not in the other.

Reads real files only. Python standard library only. Does not modify any input.

Usage (from the truthlens folder):
  python3 scripts/variant_diff.py                      # auto-find caseNN_sym.exe / caseNN.exe pairs in bins/
  python3 scripts/variant_diff.py --case case03        # one pair only
  python3 scripts/variant_diff.py --case case01 --focus main,fake_encrypt_buffer
"""
import argparse, glob, hashlib, json, os, re, struct, sys, datetime

KEYWORDS = ["encrypt", "ransom", "locked", "kill", "flag", "marker", "key", "registry"]
SCN_EXEC, SCN_READ, SCN_WRITE = 0x20000000, 0x40000000, 0x80000000


def sha256(b):
    return hashlib.sha256(b).hexdigest()


class PE:
    """Minimal PE32+ reader: headers, sections, COFF symbols, imports, .pdata."""

    def __init__(self, path):
        self.path = path
        self.data = open(path, "rb").read()
        d = self.data
        if d[:2] != b"MZ":
            raise ValueError(path + ": not a PE file")
        pe = struct.unpack_from("<I", d, 0x3C)[0]
        if d[pe:pe + 4] != b"PE\0\0":
            raise ValueError(path + ": bad PE signature")
        (self.machine, nsec, _ts, self.symptr, self.nsyms, optsz, self.characteristics) = \
            struct.unpack_from("<HHIIIHH", d, pe + 4)
        opt = pe + 24
        self.magic = struct.unpack_from("<H", d, opt)[0]
        if self.magic != 0x20B:
            raise ValueError(path + ": only PE32+ (64-bit) supported")
        self.entry_rva = struct.unpack_from("<I", d, opt + 16)[0]
        self.image_base = struct.unpack_from("<Q", d, opt + 24)[0]
        self.size_of_image = struct.unpack_from("<I", d, opt + 56)[0]
        self.import_rva, self.import_size = struct.unpack_from("<II", d, opt + 120)
        # string table for long section / symbol names
        self.strtab = b""
        if self.symptr:
            st = self.symptr + 18 * self.nsyms
            if st + 4 <= len(d):
                size = struct.unpack_from("<I", d, st)[0]
                self.strtab = d[st:st + size]
        self.sections = []
        so = opt + optsz
        for i in range(nsec):
            raw = d[so + 40 * i: so + 40 * (i + 1)]
            name = raw[:8].rstrip(b"\0").decode("latin1")
            vsize, va, rawsz, rawptr = struct.unpack_from("<IIII", raw, 8)
            flags = struct.unpack_from("<I", raw, 36)[0]
            if name.startswith("/") and name[1:].isdigit():
                off = int(name[1:])
                end = self.strtab.find(b"\0", off)
                if self.strtab and end > off:
                    name = self.strtab[off:end].decode("latin1")
            body = d[rawptr:rawptr + rawsz]
            self.sections.append(dict(name=name, rva=va, vsize=vsize, rawsize=rawsz,
                                      rawptr=rawptr, flags=flags, sha256=sha256(body)))

    # ---- helpers
    def perms(self, s):
        f = s["flags"]
        return ("R" if f & SCN_READ else "-") + ("W" if f & SCN_WRITE else "-") + ("X" if f & SCN_EXEC else "-")

    def rva_to_off(self, rva):
        for s in self.sections:
            span = max(s["vsize"], s["rawsize"])
            if s["rva"] <= rva < s["rva"] + span:
                off = rva - s["rva"] + s["rawptr"]
                return off if off < len(self.data) else None
        return None

    def read_cstr(self, off):
        end = self.data.find(b"\0", off)
        return self.data[off:end].decode("latin1")

    def bytes_at(self, rva, size):
        off = self.rva_to_off(rva)
        return None if off is None else self.data[off:off + size]

    # ---- symbols
    def functions(self):
        """Function symbols from the COFF symbol table: {name: rva}. Empty if stripped."""
        out = {}
        if not self.symptr or not self.nsyms:
            return out
        d, i = self.data, 0
        while i < self.nsyms:
            o = self.symptr + 18 * i
            nm, val, secnum, typ, sclass, naux = struct.unpack_from("<8sIhHBB", d, o)
            if nm[:4] == b"\0\0\0\0":
                off = struct.unpack_from("<I", nm, 4)[0]
                end = self.strtab.find(b"\0", off)
                name = self.strtab[off:end].decode("latin1")
            else:
                name = nm.rstrip(b"\0").decode("latin1")
            if 0 < secnum <= len(self.sections) and (typ & 0xF0) == 0x20 and sclass in (2, 3):
                # COFF symbol value is relative to its section: RVA = section RVA + value
                out[name] = self.sections[secnum - 1]["rva"] + val
            i += 1 + naux
        return out

    # ---- imports
    def imports(self):
        res = {}
        if not self.import_rva:
            return res
        off = self.rva_to_off(self.import_rva)
        while off is not None:
            oft, _t, _f, name_rva, ft = struct.unpack_from("<IIIII", self.data, off)
            if name_rva == 0:
                break
            dll = self.read_cstr(self.rva_to_off(name_rva)).lower()
            t = self.rva_to_off(oft or ft)
            funcs = []
            while t is not None:
                v = struct.unpack_from("<Q", self.data, t)[0]
                if v == 0:
                    break
                if v >> 63:
                    funcs.append("ordinal_%d" % (v & 0xFFFF))
                else:
                    o2 = self.rva_to_off(v & 0x7FFFFFFF)
                    funcs.append(self.read_cstr(o2 + 2) if o2 else "?")
                t += 8
            res[dll] = sorted(funcs)
            off += 20
        return res

    # ---- .pdata (function boundaries survive stripping)
    def runtime_functions(self):
        for s in self.sections:
            if s["name"] == ".pdata":
                blob = self.data[s["rawptr"]:s["rawptr"] + min(s["vsize"], s["rawsize"])]
                return [struct.unpack_from("<II", blob, k)
                        for k in range(0, len(blob) - 11, 12) if struct.unpack_from("<I", blob, k)[0]]
        return []

    def strings(self, minlen=6):
        return set(m.group().decode("ascii") for m in re.finditer(rb"[\x20-\x7e]{%d,}" % minlen, self.data))


def find_pairs(bins, only):
    pairs = []
    for sym in sorted(glob.glob(os.path.join(bins, "*_sym.exe"))):
        case = os.path.basename(sym)[:-8]
        stripped = os.path.join(bins, case + ".exe")
        if os.path.exists(stripped) and (not only or case == only):
            pairs.append((case, sym, stripped))
    return pairs


def load_ground_truth(root, case):
    for p in glob.glob(os.path.join(root, "samples", case + "-*", "ground_truth.json")):
        try:
            return json.load(open(p)), p
        except Exception:
            pass
    return None, None


def compare(case, sym_path, str_path, focus, root):
    a, b = PE(sym_path), PE(str_path)
    rep = {"case": case, "generated": datetime.datetime.now().isoformat(timespec="seconds"),
           "files": {"named_build": {"path": sym_path, "size": len(a.data), "sha256": sha256(a.data)},
                     "stripped_build": {"path": str_path, "size": len(b.data), "sha256": sha256(b.data)}}}

    # 1. sections
    sa = {s["name"]: s for s in a.sections}
    sb = {s["name"]: s for s in b.sections}
    sec = {"only_in_named": sorted(set(sa) - set(sb)), "only_in_stripped": sorted(set(sb) - set(sa)), "common": []}
    for n in sa:
        if n in sb:
            x, y = sa[n], sb[n]
            sec["common"].append({"name": n, "perms_named": a.perms(x), "perms_stripped": b.perms(y),
                                  "rva_same": x["rva"] == y["rva"], "rawsize_named": x["rawsize"],
                                  "rawsize_stripped": y["rawsize"], "content_identical": x["sha256"] == y["sha256"]})
    sec["count_named"], sec["count_stripped"] = len(sa), len(sb)
    rep["sections"] = sec

    # 2. symbols / functions
    fa, fb = a.functions(), b.functions()
    rep["symbols"] = {"function_symbols_named_build": len(fa), "function_symbols_stripped_build": len(fb),
                      "coff_symbol_table_stripped_build": bool(b.symptr)}

    # 3. imports
    ia, ib = a.imports(), b.imports()
    flat = lambda d: {(k, f) for k, v in d.items() for f in v}
    rep["imports"] = {"named_count": len(flat(ia)), "stripped_count": len(flat(ib)),
                      "only_in_named": sorted("%s!%s" % t for t in flat(ia) - flat(ib)),
                      "only_in_stripped": sorted("%s!%s" % t for t in flat(ib) - flat(ia)),
                      "identical": flat(ia) == flat(ib)}

    # 4. strings
    sta, stb = a.strings(), b.strings()
    only_a = sorted(sta - stb)
    names = set(fa)
    rep["strings"] = {"named_count": len(sta), "stripped_count": len(stb), "common_count": len(sta & stb),
                      "only_in_named_count": len(only_a), "only_in_stripped_count": len(stb - sta),
                      "only_in_named_examples": only_a[:15],
                      "function_names_present_as_strings_named": len(names & sta),
                      "function_names_present_as_strings_stripped": len(names & stb)}
    kw = {}
    for k in KEYWORDS:
        kw[k] = {"named": sorted(s for s in sta if k in s.lower())[:5],
                 "stripped": sorted(s for s in stb if k in s.lower())[:5]}
    rep["keyword_strings"] = {k: v for k, v in kw.items() if v["named"] or v["stripped"]}

    # 5. code comparison
    text_a, text_b = sa.get(".text"), sb.get(".text")
    code_same = bool(text_a and text_b and text_a["sha256"] == text_b["sha256"])
    rf_a, rf_b = a.runtime_functions(), b.runtime_functions()
    rep["code"] = {".text_identical": code_same, "entry_rva_same": a.entry_rva == b.entry_rva,
                   "image_base_same": a.image_base == b.image_base,
                   "function_table_entries_named": len(rf_a), "function_table_entries_stripped": len(rf_b),
                   "function_table_identical": rf_a == rf_b}

    # 6. focus functions: visible by name in named build; same bytes at same address in stripped build?
    gt, gt_path = load_ground_truth(root, case)
    fn_report = []
    wanted = list(focus)
    if gt and "addresses" in gt:
        for k in gt["addresses"]:
            if k not in wanted:
                wanted.append(k)
    bounds = {s: e for s, e in rf_b}
    for name in wanted:
        entry = {"name": name, "in_named_build": name in fa, "in_stripped_build_symbols": name in fb}
        if name in fa:
            rva = fa[name]
            if a.rva_to_off(rva) is None:
                entry["note"] = "symbol address is not inside any section of this file"
            else:
                end = bounds.get(rva)
                entry["address"] = hex(a.image_base + rva)
                if end:
                    size = end - rva
                    ba, bb = a.bytes_at(rva, size), b.bytes_at(rva, size)
                    entry["size_bytes"] = size
                    entry["code_bytes_identical_in_stripped_build"] = (ba is not None and ba == bb)
                    entry["stripped_build_ghidra_name_would_be"] = "FUN_%x" % (a.image_base + rva)
                else:
                    entry["note"] = "no function-table entry found, bytes not compared"
        fn_report.append(entry)
    rep["focus_functions"] = fn_report
    rep["ground_truth_file"] = gt_path

    # 7. conclusions generated from the measured results above (no fixed text for numbers)
    c = []
    lost = len(fa) - len(fb)
    if lost > 0:
        c.append("%d function names visible in the named build are gone from the stripped build, so functions "
                 "must be identified from code, cross-references and strings instead of names." % lost)
    if sec["only_in_named"]:
        c.append("Sections present only in the named build: %s. These hold debug/symbol information a reverse "
                 "engineer loses after stripping." % ", ".join(sec["only_in_named"]))
    if rep["imports"]["identical"]:
        c.append("The import table is identical in both builds, so API-based capability clues are unaffected by stripping.")
    else:
        c.append("The import tables differ; compare them before trusting capability clues across builds.")
    if rep["strings"]["common_count"]:
        hit = [k for k, v in rep["keyword_strings"].items() if v["stripped"]]
        c.append("%d strings survive stripping%s." % (rep["strings"]["common_count"],
                 (" (keyword strings still visible: " + ", ".join(hit) + ")") if hit else ""))
    if code_same and rep["code"]["function_table_identical"]:
        c.append("The .text code and the function table are byte-identical: stripping changed how the program is "
                 "represented, not what it does.")
    elif not code_same:
        c.append("The .text section differs between builds, so the builds are NOT functionally identical; do not "
                 "transfer addresses between them without checking.")
    found = [f for f in fn_report if f["in_named_build"]]
    same_fn = [f for f in found if f.get("code_bytes_identical_in_stripped_build")]
    if found:
        c.append("%d of %d focus functions found in the named build have identical code bytes at the same "
                 "address in the stripped build (only the name is lost)." % (len(same_fn), len(found)))
    missing = [f["name"] for f in fn_report if not f["in_named_build"]]
    if missing:
        c.append("Not found by name in the named build (check spelling): " + ", ".join(missing))
    rep["conclusions"] = c
    return rep


def text_report(r):
    L = ["=" * 70, "BUILD-VARIANT DIFFERENTIAL ANALYSIS: " + r["case"], "=" * 70]
    for k, v in r["files"].items():
        L.append("%-15s %s  (%d bytes)\n%15s sha256 %s" % (k, v["path"], v["size"], "", v["sha256"]))
    s = r["sections"]
    L += ["", "SECTIONS: named=%d stripped=%d" % (s["count_named"], s["count_stripped"]),
          "  only in named build   : " + (", ".join(s["only_in_named"]) or "none"),
          "  only in stripped build: " + (", ".join(s["only_in_stripped"]) or "none"),
          "  common sections with identical content: %d of %d" % (sum(x["content_identical"] for x in s["common"]), len(s["common"]))]
    for x in s["common"]:
        if not x["content_identical"] or x["perms_named"] != x["perms_stripped"]:
            L.append("    changed: %s (content identical=%s, perms %s -> %s)" % (x["name"], x["content_identical"], x["perms_named"], x["perms_stripped"]))
    y = r["symbols"]
    L += ["", "SYMBOLS: function symbols named=%d stripped=%d" % (y["function_symbols_named_build"], y["function_symbols_stripped_build"])]
    i = r["imports"]
    L += ["", "IMPORTS: named=%d stripped=%d identical=%s" % (i["named_count"], i["stripped_count"], i["identical"])]
    t = r["strings"]
    L += ["", "STRINGS: named=%d stripped=%d common=%d only-in-named=%d only-in-stripped=%d" %
          (t["named_count"], t["stripped_count"], t["common_count"], t["only_in_named_count"], t["only_in_stripped_count"])]
    for k, v in r["keyword_strings"].items():
        L.append("  keyword '%s': named=%s | stripped=%s" % (k, v["named"][:2], v["stripped"][:2]))
    c = r["code"]
    L += ["", "CODE: .text identical=%s, entry point same=%s, function table identical=%s" %
          (c[".text_identical"], c["entry_rva_same"], c["function_table_identical"])]
    if r["focus_functions"]:
        L.append("FOCUS FUNCTIONS:")
        for f in r["focus_functions"]:
            L.append("  %-22s named build: %-5s address=%-14s identical bytes in stripped build: %s  (stripped build shows: %s)" %
                     (f["name"], f["in_named_build"], f.get("address", "-"), f.get("code_bytes_identical_in_stripped_build", "-"),
                      f.get("stripped_build_ghidra_name_would_be", "-")))
    L += ["", "WHAT THIS MEANS (generated from the measurements above):"] + ["  - " + x for x in r["conclusions"]]
    return "\n".join(L)


def main():
    ap = argparse.ArgumentParser(description="Compare named and stripped builds of the same binary.")
    ap.add_argument("--root", default=".", help="truthlens folder (default: current folder)")
    ap.add_argument("--bins", default=None, help="folder with caseNN.exe and caseNN_sym.exe (default: <root>/bins)")
    ap.add_argument("--case", default=None, help="only this case, e.g. case03")
    ap.add_argument("--focus", default="main", help="comma-separated function names to track")
    ap.add_argument("--out", default=None, help="output folder (default: <root>/evidence/variant_diff)")
    a = ap.parse_args()
    bins = a.bins or os.path.join(a.root, "bins")
    out = a.out or os.path.join(a.root, "evidence", "variant_diff")
    os.makedirs(out, exist_ok=True)
    pairs = find_pairs(bins, a.case)
    if not pairs:
        print("No caseNN_sym.exe / caseNN.exe pairs found in", bins)
        sys.exit(1)
    summary = []
    for case, sym, stripped in pairs:
        r = compare(case, sym, stripped, [f for f in a.focus.split(",") if f], a.root)
        json.dump(r, open(os.path.join(out, case + "_variant_diff.json"), "w"), indent=2)
        txt = text_report(r)
        open(os.path.join(out, case + "_variant_diff.txt"), "w").write(txt + "\n")
        print(txt + "\n")
        summary.append({"case": case, "text_identical": r["code"][".text_identical"],
                        "names_lost": r["symbols"]["function_symbols_named_build"] - r["symbols"]["function_symbols_stripped_build"],
                        "imports_identical": r["imports"]["identical"]})
    json.dump(summary, open(os.path.join(out, "summary.json"), "w"), indent=2)
    print("Saved reports to", out)


if __name__ == "__main__":
    main()
