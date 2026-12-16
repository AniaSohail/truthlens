# What changed

Only two scripts changed: `scripts/callgraph_objdump.py` and `scripts/capability_assess.py`.
`frida_run.py`, `verdict_engine.py`, `correlate.py` and all other repository scripts are untouched.

## Fix 1: failed Frida runs (capability_assess.py)
- New `run_problems(facts, fn)`: a run is invalid for NEGATIVE evidence if it has `timed_out`, has `hook_errors`, or has no `function_hits` entry for the capability's function.
- Invalid runs still count as positive evidence (observed), but never as "not observed". They cannot create `conditional` or `dormant_in_analysed_path`.
- All runs invalid and nothing observed -> `unverified`, with the reason in `basis`.
- Each run record gains `valid_for_negative_evidence`, `problems`, `counted_as`. Excluded runs are listed in `limitations`.

## Fix 2: unknown reachability (callgraph_objdump.py)
- Reachability is true / false / null for every named function.
- null when: no direct path, unresolved indirect calls exist in ANY function reached from main, and the function's address is used as a value in code (`lea`/`mov`/`push`) or stored in a data section (.data, .rdata, .rodata, .init_array, ...). Also null when the data cannot be checked (PIE ELF).
- false when there are no unresolved indirect calls in the reached code, or when the address is never used as a value (the reason is written into `reachability_basis`).
- Output: `facts.reachability` (full tri-state), `facts.reachability_basis`, `facts.reachable_unknown`, `facts.address_taken`, `facts.unresolved_indirect_call_site_count`.
- `facts.reachable` keeps only DEFINITE answers (unknown functions are left out). Reason: `verdict_engine.static_vote()` does `bool(r[k])`, which turns a null into a False vote. Leaving the key out makes it cast no vote.
- capability_assess.py reads `reachability`; null means no `reachable` state and no `dormant` claim based on the call graph.
- Run it on the STRIPPED build (a symbol build puts function addresses in its symbol/debug tables).

## Fix 3: unfilled addresses
- `load_known()` (call graph) and `address_errors()` (capability_assess) stop with a clear message that names the bad entries (for example `main = '0xFILL_IN'`) and the commands to fix them. No traceback.
- Missing `main`, or a capability function that is not in the ground truth, also gives a clear error.

## Fix 4: exact API names (capability_assess.py)
- New `norm_api()`: strips `@plt` / `@version` suffixes and `__imp_`, lower-cases, then compares for equality.
- "open" no longer matches `fopen` or `popen`. `CreateFileA` and `CreateFileW` are different names.

## Not changed
- No change to evidence formats, file locations, command lines, or the other scripts.
- Older `callgraph.json` files (without `reachability`) are still read; the record notes that unknown results were not distinguished.
