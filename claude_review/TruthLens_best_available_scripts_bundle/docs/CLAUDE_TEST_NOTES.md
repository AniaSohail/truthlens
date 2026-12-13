# TruthLens: what was tested, what was not, and how to run the new pieces

## Where these files fit
They support the final plan (binary capability and execution-path analysis). Copy `scripts/` over your repo's `scripts/`.
The earlier rules engine, trace store, and detection dashboard are NOT part of the final plan and are not needed.

## New or changed files
- `callgraph_objdump.py` (new): direct-call graph and reachability from `main`, plus the library/API calls made by each named function. Works on stripped ELF and PE files. Writes `evidence/<caseNN>/callgraph.json` in the format your `verdict_engine.py` already reads.
- `capability_assess.py` (new): combines static findings and each Frida run into one record per capability, with states (indicator_only, implemented, reachable, conditional, dormant_in_analysed_path, observed, unverified), the basis for each state, the condition of every run, evidence file references, the binary hash, and limitations. Writes `assessment/<caseNN>.json`.
- `correlate.py` (support): run loading and condition handling used by `capability_assess.py`. Needs `verdict_engine.py` in the same folder.
- `frida_run.py` (changed): adds `paths_state` (exists, size, sha256 of each `expect_paths` file after the run), labels registry entries as `key:` or `value:`, and adds a `limitations` list to the facts.
- `verdict_engine.py` (changed): fixes "writes no files" being read as a claim that files are written, stops ignoring "prints text", and adds the conditions (which runs showed the behavior and which did not) to the reasons.

## Run order (repo root)
1. Build the case, fill addresses (your `build_case.sh`).
2. Run the Frida jobs (your `make_jobs.py`, `submit_job.py`, `watcher.py`).
3. `python scripts/callgraph_objdump.py samples/<case>/ground_truth.json bins/<caseNN>.exe`
   (for .exe files this needs `x86_64-w64-mingw32-objdump`, which is installed with mingw on the Linux VM; the call graph only reads the file, so run it there.)
4. Write `samples/<case>/capabilities.json` (format in the header of `capability_assess.py`), using Zainab's verified findings.
5. `python scripts/capability_assess.py`
6. `python scripts/verdict_engine.py` for the AI-claim comparison.

## What was actually run (on a Linux machine, with Frida 17.31.1)
- `frida_run.py`: 5 jobs against stripped Linux builds of four small test programs (fake encryptor, environment-triggered marker write, kill switch, dead code). Hooks, ASLR-safe address hooks, environment queries, file writes, and `expect_paths` all behaved correctly.
- `watcher.py` and `submit_job.py`: two jobs went through the queue; heartbeat, `.done` files, and evidence output worked. This was on one local folder, not a shared-folder VM setup.
- `callgraph_objdump.py`: 4 stripped ELF files and 2 stripped PE files (built with mingw). Reachability and library calls were correct on all of them, after fixing three bugs found during testing (objdump's `0x` address format on PE, import-table calls made through a register, and stubs after a function being credited to it).
- `capability_assess.py`: ran on the 4 Linux cases using the real call graph and the real Frida runs. Example: the marker-write capability came out as implemented, reachable, observed, and conditional, with the trigger `env:TL_MODE=maintenance`; the fake encryptor came out as indicator_only and dormant_in_analysed_path.
- `verdict_engine.py`: run on two claims against this real evidence; the case02 "writes no files" claim was marked CONTRADICTED with the run conditions in the reason.

## What was NOT tested
- Anything on your actual Windows binaries or VMs: the Windows hooks (`CreateFileW/A`, `Reg*`, `CreateProcess*`, `getenv`), snapshots, and the shared-folder queue.
- Ghidra, Capa, Angr, and Frida's handling of real project samples.
- Real AI claims against real evidence.
- The evidence produced in this sandbox came from my own small Linux programs. It is NOT project evidence and must not appear in the report as if it were.

## Known limits (state them in the report)
- Reachability covers direct calls from `main` only. Function pointers, callbacks, and data-driven dispatch are not resolved; "reachable: false" does not prove a function can never run.
- `files_written` means a file was opened for writing. Use `paths_state` to confirm the file really has content.
- The verdict engine still reads claim text with keyword rules. It is a limited classifier, not general claim verification, and it treats a behavior as true if any run shows it (the reasons now show the conditions).
- Not observing something in one run says nothing about other inputs or environments.
