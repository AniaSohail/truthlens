# TruthLens: corrected scripts for review (NOT integrated into any repository)

## Review these
- `scripts/callgraph_objdump.py` (corrected, complete file): tri-state reachability, validation of unfilled addresses.
- `scripts/capability_assess.py` (corrected, complete file): invalid Frida runs are not negative evidence, exact API-name matching, validation of unfilled addresses.
- `CHANGES.md`: exactly what changed and why.
- `tests/test_audit_fixes.py`: the tests for all four fixes.

## Only for running the tests (do NOT copy into your repo)
- `support/`: unchanged copies of `correlate.py`, `verdict_engine.py`, `frida_run.py` from the earlier delivery.
- `previous/`: the earlier versions of the two scripts above, used for the before-and-after checks.

## Run the tests
    python tests/test_audit_fixes.py
Needs python3, gcc, binutils. Optional: `pip install frida` (real failed-run test) and mingw-w64 (static PE test).
Tests that need an optional tool are reported as SKIP.
The test programs are written by the test script. They are not your TruthLens samples, and nothing here has been run on your binaries.
