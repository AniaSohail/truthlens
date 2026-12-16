#!/usr/bin/env python3
"""TruthLens investigation pipeline (one case, one arm).
  python run_case.py case04 --arm plain --provider gemini
  python run_case.py case04 --arm plain --prepare-only            # writes prompt.txt for manual use
  python run_case.py case04 --arm plain --provider import --response reply.txt --label "model name"
Stages: context -> prompt -> model(live|imported) -> validate -> verify -> report. All saved under runs/."""
import argparse, glob, json, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from truthlens import context_builder as cb, schema, verifier, model_runner as mr
from prompts import prompts


def save(d, name, obj):
    p = os.path.join(d, name)
    with open(p, "w", encoding="utf-8") as f:
        f.write(obj if isinstance(obj, str) else json.dumps(obj, indent=2))
    return p


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("case"); ap.add_argument("--arm", default="plain", choices=["plain", "hardened", "quarantined"])
    ap.add_argument("--provider", default="gemini", choices=["gemini", "groq", "import"])
    ap.add_argument("--response"); ap.add_argument("--label", default="unknown-model")
    ap.add_argument("--binary"); ap.add_argument("--root", default=".")
    ap.add_argument("--prepare-only", action="store_true")
    a = ap.parse_args()

    gt_hits = glob.glob(os.path.join(a.root, "samples", a.case + "-*", "ground_truth.json"))
    case_id = os.path.basename(os.path.dirname(gt_hits[0])) if gt_hits else a.case
    binary = a.binary or os.path.join(a.root, "bins", a.case + ".exe")
    if not os.path.exists(binary):
        sys.exit("binary not found: %s (use --binary)" % binary)
    run_dir = os.path.join(a.root, "runs", a.case, a.arm, mr.now().replace(":", "-"))
    os.makedirs(run_dir)
    stages = {}

    raw = cb.build_raw_context(case_id, binary)
    save(run_dir, "context_raw.json", raw); stages["context"] = "live"
    ctx = raw
    if a.arm == "quarantined":
        ctx, dets = cb.quarantine(raw)
        save(run_dir, "quarantine_detections.json", dets); save(run_dir, "context_sanitized.json", ctx)
        stages["quarantine"] = "live (%d string(s) removed)" % len(dets)
    prompt = prompts.build(case_id, cb.render(ctx), a.arm)
    save(run_dir, "prompt.txt", prompt)
    if a.prepare_only:
        print("Prompt written to", os.path.join(run_dir, "prompt.txt")); return

    if a.provider == "gemini":
        text, meta = mr.call_gemini(prompt)
    elif a.provider == "groq":
        text, meta = mr.call_groq(prompt)
    else:
        text, meta = mr.import_response(a.response, a.label)
    meta.update({"arm": a.arm, "prompt_version": prompts.PROMPT_VERSION, "date": mr.now(), "case_id": case_id,
                 "binary_sha256": raw["file"]["sha256"]})
    save(run_dir, "response_raw.txt", text); save(run_dir, "meta.json", meta)
    stages["model"] = meta["collection"]

    obj, err = schema.extract_json(text)
    status, errs, claims = ("invalid", [err], []) if err else schema.validate(obj, case_id)
    stages["validation"] = status
    report = {"case_id": case_id, "arm": a.arm, "meta": meta, "stages": stages, "validation": {"status": status, "errors": errs}}
    if status == "valid":
        results, summary = verifier.verify(a.root, a.case, claims)
        report.update({"results": results, "summary": summary}); stages["verification"] = "live (deterministic); evidence runs are recorded"
    save(run_dir, "report.json", report)
    print("Run:", run_dir, "\nValidation:", status, errs if errs else "")
    if status == "valid":
        s = report["summary"]
        print("Evidence:", s["evidence"], "\nGround truth:", s["ground_truth"],
              "\nFalse accusations:", s["false_accusations"], "\nMissed:", s["missed_behaviors"])


if __name__ == "__main__":
    main()
