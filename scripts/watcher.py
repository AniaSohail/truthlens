#!/usr/bin/env python3
"""TruthLens sandbox watcher.  Owner: Ania.

Runs INSIDE a sandbox VM. Watches <root>/queue/*.json, runs each job with frida_run,
writes the evidence, then writes queue/<job_id>.done (JSON: status ok|error). The host
reverts the snapshot after it sees .done.  Also writes queue/watcher.alive every few
seconds so the host can tell the watcher is up (take the 'clean-ready' snapshot only
when that file is fresh).

Windows VM:   py watcher.py --root T:\\
Linux VM:     python3 watcher.py --root /mnt/truthlens
Self-test:    python watcher.py --root <repo> --once      (process what is queued, then exit)
"""
import argparse, json, os, shutil, socket, sys, time, traceback
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import frida_run

MAX_BAD_READS = 5


def log(fh, msg):
    line = "%s %s" % (time.strftime("%H:%M:%S"), msg)
    print(line, flush=True)
    try:
        fh.write(line + "\n"); fh.flush()
    except Exception:
        pass


def stable_load(path):
    """Return parsed JSON, or None if the file is still being copied / half-written."""
    try:
        s1 = os.path.getsize(path)
        time.sleep(0.3)
        if s1 == 0 or s1 != os.path.getsize(path):
            return None
        return frida_run.load_json(path)
    except Exception:
        return None


def finish(queue, job_id, status, started):
    status.update({"job_id": job_id, "finished": time.strftime("%Y-%m-%d %H:%M:%S"),
                   "elapsed_s": round(time.time() - started, 2), "host": socket.gethostname()})
    frida_run.write_json_atomic(os.path.join(queue, job_id + ".done"), status)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--root", required=True)
    ap.add_argument("--poll", type=float, default=1.0)
    ap.add_argument("--once", action="store_true")
    a = ap.parse_args()
    root = os.path.abspath(a.root)
    queue = os.path.join(root, "queue")
    taken = os.path.join(queue, "taken")
    os.makedirs(taken, exist_ok=True)
    logfh = open(os.path.join(queue, "watcher.log"), "a", encoding="utf-8")
    log(logfh, "watching %s" % queue)
    bad, last_beat = {}, 0.0
    while True:
        if time.time() - last_beat > 5:
            try: frida_run.write_json_atomic(os.path.join(queue, "watcher.alive"),
                                              {"time": time.time(), "host": socket.gethostname()})
            except Exception: pass
            last_beat = time.time()
        for name in sorted(os.listdir(queue)):
            if not name.endswith(".json"):
                continue
            path = os.path.join(queue, name)
            job = stable_load(path)
            if job is None:
                bad[name] = bad.get(name, 0) + 1
                if bad[name] < MAX_BAD_READS:
                    continue                      # maybe still syncing; retry next loop
                job_id, started = name[:-5], time.time()
                shutil.move(path, os.path.join(taken, name))
                finish(queue, job_id, {"status": "error", "detail": "job file is not valid JSON"}, started)
                log(logfh, "%s error (bad json)" % job_id)
                continue
            job_id = str(job.get("job_id") or name[:-5])
            started = time.time()
            shutil.move(path, os.path.join(taken, name))
            try:
                status = {"status": "ok", "evidence": frida_run.run_job(job, root)}
            except Exception:
                status = {"status": "error", "detail": traceback.format_exc()}
            finish(queue, job_id, status, started)
            log(logfh, "%s %s" % (job_id, status["status"]))
        if a.once:
            return
        time.sleep(a.poll)


if __name__ == "__main__":
    main()
