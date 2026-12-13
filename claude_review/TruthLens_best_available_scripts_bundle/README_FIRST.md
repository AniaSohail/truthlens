# TruthLens — best available combined script bundle

This bundle combines the original full Claude script package with the later updated `capability_assess.py` and the audit test file.

## Contents

### Active scripts (`scripts/`)
- `callgraph_objdump.py` — original Claude version. **Still needs the indirect-call/unknown-reachability fix.** The included version can mark a function `reachable: false` even when an unresolved indirect call may reach it.
- `capability_assess.py` — later updated version. Adds safeguards for invalid Frida runs, address validation, and exact API-name matching.
- `correlate.py` — original support module used by capability assessment and verdict engine.
- `frida_run.py` — original Claude replacement. Windows hooks and the user's actual Windows/VM environment have not been validated by the supplied test notes.
- `verdict_engine.py` — original Claude replacement. It is a keyword-based claim classifier, not general AI claim verification. It contains `static_vote`, used by the audit test.

### Tests and notes
- `tests/test_audit_fixes.py` — Claude's targeted audit tests. These are not project evidence.
- `docs/CLAUDE_TEST_NOTES.md` — Claude's notes about its own tests and limitations. Its test results refer to Claude's Linux test programs, not the user's actual TruthLens samples.

## Important status — do not treat this as fully validated

The later ZIP did **not** include an updated `callgraph_objdump.py`, `frida_run.py`, or `verdict_engine.py`. Therefore this is the best combined set currently available, not a completed/final validated integration.

In particular:
1. `callgraph_objdump.py` is still the earlier version. It reports boolean reachability and does not conservatively return unknown for unresolved indirect calls.
2. The test suite expects the fixed callgraph output schema (`facts.reachability`, `reachable_unknown`, `reachability_basis`) and therefore is expected to fail against the included original callgraph script until that fix is added.
3. The `capability_assess.py` update expects the newer callgraph schema for tri-state reachability, while retaining compatibility with older boolean output with a warning.
4. No end-to-end test against the user's real TruthLens binaries, Frida evidence, Windows hooks, or actual AI claims is established by this bundle.

## Safe integration instructions

1. Back up the current repository before copying anything.
2. Copy the five files in `scripts/` into the repository's `scripts/` folder, but do not overwrite local files until you have compared them.
3. Keep the original capability assessor separately if you want a rollback copy; the included `capability_assess.py` is the newer version.
4. Do not present the synthetic tests in `tests/test_audit_fixes.py` as project results.
5. Before relying on reachability conclusions, update and test `callgraph_objdump.py` so unresolved indirect-call targets become `unknown`, not `false`.
6. Then run the tests and test each actual TruthLens case. Record skipped tests and environment-specific limitations honestly.

## Expected dependencies

Python 3.10+ is recommended. The scripts use standard-library modules; callgraph analysis additionally requires a compatible `objdump`. Frida is required for runtime instrumentation. PE analysis on Linux may require MinGW binutils. Actual requirements depend on the binary format and host OS.
