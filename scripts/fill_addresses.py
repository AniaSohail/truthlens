#!/usr/bin/env python3
"""TruthLens: copy real function addresses from the SYMBOL build into ground_truth.json.  Owner: Ania.
Usage: python fill_addresses.py samples/case01-x/ground_truth.json bins/case01_sym.exe
Every key under "addresses" is looked up with nm and overwritten (so rebuilds stay correct)."""
import json, subprocess, sys

def main():
    gt_path, exe = sys.argv[1], sys.argv[2]
    nm = "x86_64-w64-mingw32-nm" if exe.endswith(".exe") else "nm"
    out = subprocess.run([nm, exe], capture_output=True, text=True, check=True).stdout
    syms = {}
    for line in out.splitlines():
        p = line.split()
        if len(p) == 3 and p[1] in ("T", "t"):
            syms[p[2]] = "0x%X" % int(p[0], 16)
    with open(gt_path, encoding="utf-8-sig") as fh:
        gt = json.load(fh)
    missing = []
    for name in list(gt.get("addresses", {})):
        if name in syms: gt["addresses"][name] = syms[name]
        else: missing.append(name)
    with open(gt_path, "w", encoding="utf-8") as fh:
        json.dump(gt, fh, indent=2); fh.write("\n")
    print("addresses:", json.dumps(gt.get("addresses", {})))
    if missing:
        print("ERROR: not found in nm output:", missing); sys.exit(1)

if __name__ == "__main__":
    main()
