#!/usr/bin/env bash
# TruthLens case builder.  Owner: Ania.   Run on the Linux VM (needs mingw-w64).
# Usage:  bash scripts/build_case.sh case01            (from the repo root)
#         LIBS="-ladvapi32" bash scripts/build_case.sh case05
# Makes bins/caseNN_sym.exe (symbols) and bins/caseNN.exe (stripped), then writes the
# real function addresses from the symbol build into the case's ground_truth.json.
set -euo pipefail
id="${1:?usage: build_case.sh caseNN}"
dir=$(ls -d samples/${id}-* 2>/dev/null | head -n1)
[ -n "$dir" ] || { echo "no samples/${id}-* folder"; exit 1; }
CC=x86_64-w64-mingw32-gcc; NM=x86_64-w64-mingw32-nm; STRIP=x86_64-w64-mingw32-strip
mkdir -p bins
$CC -g -O0 -o "bins/${id}_sym.exe" "$dir/source.c" ${LIBS:-}
cp "bins/${id}_sym.exe" "bins/${id}.exe"
$STRIP "bins/${id}.exe"
echo "--- nm on stripped build (should say no symbols):"
$NM "bins/${id}.exe" 2>&1 | head -n2 || true
python3 "$(dirname "$0")/fill_addresses.py" "$dir/ground_truth.json" "bins/${id}_sym.exe"
