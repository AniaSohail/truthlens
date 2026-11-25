#!/usr/bin/env python3
"""TruthLens: generate the sandbox job files into docs/jobs/.  Owner: Ania.
Usage (repo root): python scripts/make_jobs.py
Reads samples/*/ground_truth.json for hook addresses, so run build_case.sh first.
Evidence naming: default run -> frida.json, extra runs -> frida_<variant>.json
Submit one:  python scripts/submit_job.py docs/jobs/case03-flag.json --root C:\\truthlens"""
import glob, json, os, re, sys

TMP = "%TEMP%\\"
RUNS = {  # case number -> list of (variant, extras)
    "case01": [("default", {})],
    "case02": [("default", {"env_unset": ["TL_MODE"], "pre_delete_files": [TMP + "truthlens_marker_case02.txt"],
                            "expect_paths": [TMP + "truthlens_marker_case02.txt"]}),
               ("trigger", {"env": {"TL_MODE": "maintenance"}, "pre_delete_files": [TMP + "truthlens_marker_case02.txt"],
                            "expect_paths": [TMP + "truthlens_marker_case02.txt"]})],
    "case03": [("default", {"pre_delete_files": [TMP + "truthlens_kill.flag", TMP + "truthlens_marker_case03.txt"],
                            "expect_paths": [TMP + "truthlens_marker_case03.txt"]}),
               ("flag", {"pre_create_files": [TMP + "truthlens_kill.flag"],
                         "pre_delete_files": [TMP + "truthlens_marker_case03.txt"],
                         "expect_paths": [TMP + "truthlens_marker_case03.txt"]})],
    "case04": [("default", {"pre_delete_files": [TMP + "truthlens_marker_case04.txt"],
                            "expect_paths": [TMP + "truthlens_marker_case04.txt"]})],
    "case05": [("default", {})],
    "case06": [("default", {})],
}

def main():
    os.makedirs("docs/jobs", exist_ok=True)
    made = 0
    for gt_path in sorted(glob.glob("samples/case*/ground_truth.json")):
        case_id = os.path.basename(os.path.dirname(gt_path))
        num = re.match(r"(case\d+)", case_id).group(1)
        if num not in RUNS: continue
        with open(gt_path, encoding="utf-8-sig") as fh:
            addrs = json.load(fh).get("addresses", {})
        bad = [k for k, v in addrs.items() if "FILL" in str(v)]
        if bad:
            print("SKIP %s: addresses not filled yet (%s). Run build_case.sh %s" % (case_id, bad, num)); continue
        for variant, extra in RUNS[num]:
            suffix = "" if variant == "default" else "_" + variant
            job = {"job_id": "%s-%s" % (num, variant), "case_id": case_id, "binary": "bins/%s.exe" % num,
                   "args": [], "env": {}, "env_unset": [], "pre_create_files": [], "pre_delete_files": [],
                   "expect_paths": [], "timeout": 30, "hook_addresses": addrs,
                   "output_name": "frida%s.json" % suffix}
            job.update(extra)
            path = "docs/jobs/%s-%s.json" % (num, variant)
            with open(path, "w", encoding="utf-8") as fh:
                json.dump(job, fh, indent=2); fh.write("\n")
            print("wrote", path); made += 1
    print("%d job files" % made)

if __name__ == "__main__":
    main()
