#!/usr/bin/env python3
"""TruthLens job submitter (HOST side).  Owner: Ania.

Usage:  python scripts/submit_job.py docs/job_example.json [--root C:\\truthlens] [--wait 120]
Drops the job into queue/ (atomically), waits for queue/<job_id>.done, prints the result.
Exit code 0 = ok, 1 = error/timeout. Does NOT revert the snapshot; do that after it returns.
"""
import argparse, json, os, sys, time

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("job")
    ap.add_argument("--root", default=os.getcwd())
    ap.add_argument("--wait", type=float, default=120)
    a = ap.parse_args()
    with open(a.job, encoding="utf-8-sig") as fh:
        job = json.load(fh)
    job_id = job.get("job_id") or job["case_id"]
    queue = os.path.join(os.path.abspath(a.root), "queue")
    alive = os.path.join(queue, "watcher.alive")
    try:
        age = time.time() - json.load(open(alive))["time"]
        if age > 20: print("WARNING: watcher heartbeat is %.0fs old; is it running?" % age)
    except Exception:
        print("WARNING: no watcher heartbeat found; is the watcher running in the VM?")
    done = os.path.join(queue, job_id + ".done")
    if os.path.exists(done): os.remove(done)
    tmp = os.path.join(queue, job_id + ".tmp")
    with open(tmp, "w", encoding="utf-8") as fh: json.dump(job, fh, indent=2)
    os.replace(tmp, os.path.join(queue, job_id + ".json"))
    print("submitted", job_id)
    end = time.time() + a.wait
    while time.time() < end:
        if os.path.exists(done):
            time.sleep(0.3)
            res = json.load(open(done, encoding="utf-8-sig"))
            print(json.dumps(res, indent=2))
            sys.exit(0 if res.get("status") == "ok" else 1)
        time.sleep(1)
    print("TIMEOUT waiting for", done); sys.exit(1)

if __name__ == "__main__":
    main()
