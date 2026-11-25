#!/usr/bin/env python3
"""TruthLens sandbox watcher. Owner: Ania.

Runs inside a sandbox VM. Watches <root>/queue/*.json, runs each job with frida_run,
writes evidence, then writes queue/<job_id>.done. The host reverts the snapshot after `done`.

Windows VM:  py watcher.py --root T:\\
Linux VM:    python3 watcher.py --root /mnt/hgfs/truthlens
"""
import argparse, json, os, shutil, sys, time, traceback
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import frida_run

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--root", required=True)
    ap.add_argument("--poll", type=float, default=1.0)
    a = ap.parse_args()
    queue = os.path.join(a.root, "queue")
    taken = os.path.join(queue, "taken")
    os.makedirs(taken, exist_ok=True)
    print("watching", queue, flush=True)
    while True:
        for name in sorted(os.listdir(queue)):
            if not name.endswith(".json"):
                continue
            path = os.path.join(queue, name)
            time.sleep(0.3)                      # let the shared folder finish syncing
            try:
                with open(path) as fh:
                    job = json.load(fh)
            except Exception:
                continue                         # half-written, retry next loop
            job_id = job.get("job_id", name[:-5])
            shutil.move(path, os.path.join(taken, name))
            status = {"status": "ok"}
            try:
                status["evidence"] = frida_run.run_job(job, a.root)
            except Exception:
                status = {"status": "error", "detail": traceback.format_exc()}
            with open(os.path.join(queue, job_id + ".done"), "w") as fh:
                json.dump(status, fh)
            print(job_id, status["status"], flush=True)
        time.sleep(a.poll)

if __name__ == "__main__":
    main()
