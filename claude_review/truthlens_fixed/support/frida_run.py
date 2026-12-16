#!/usr/bin/env python3
"""TruthLens Frida runner.  Owner: Ania.

Usage:
    python frida_run.py JOB.json [--root REPO_ROOT]

Runs ONE of our own harmless samples under Frida and writes
    <root>/evidence/<caseNN>/<output_name>      (default frida.json)
in the shared evidence format {"case_id", "tool", "facts": {...}}.
Works on Windows (PE) and Linux (ELF).  Job fields: see docs/job_example.json.

Job fields
  job_id, case_id, binary           required: case_id, binary (relative to root or absolute)
  args, env, env_unset              env is ADDED to the normal environment; env_unset removes names
  pre_create_files                  created empty before the run (e.g. a kill-switch flag file)
  pre_delete_files                  deleted before the run (so "marker appears" means THIS run made it)
  expect_paths                      checked AFTER the run -> facts.paths_exist
  hook_addresses                    {name: "0xADDR"} taken from the SYMBOL build (ASLR-safe)
  timeout, output_name, case_dir, cwd
%VAR% / $VAR in paths, args and env values are expanded on the machine that runs the sample.
"""
import argparse, hashlib, json, os, platform, re, sys, threading, time
import frida

MAX_EVENTS = 20000
IGNORE_PREFIXES = ("c:\\windows", "\\\\?\\c:\\windows", "\\\\.\\", "conout$", "conin$",
                   "/proc", "/sys", "/etc/ld", "/lib", "/usr/lib", "/dev")

JS = r"""
'use strict';
const HOOKS = __HOOKS__;           // {name: "0xADDR"} from the symbol build
function exp(mod, name) {          // works on Frida 16 and 17
  try { if (typeof Module.findExportByName === 'function') return Module.findExportByName(mod, name); } catch (e) {}
  try { if (mod === null && typeof Module.findGlobalExportByName === 'function') return Module.findGlobalExportByName(name); } catch (e) {}
  try { const m = Process.findModuleByName(mod); if (m) return m.findExportByName(name); } catch (e) {}
  return null;
}
function emit(api, d) { d = d || {}; d.api = api; send(d); }
function rs(p, wide) { try { return wide ? p.readUtf16String() : p.readUtf8String(); } catch (e) { return null; } }
function attach(mod, name, cb) {
  const p = exp(mod, name);
  if (p === null || p === undefined) return false;
  Interceptor.attach(p, cb); return true;
}

// ---- function-address hooks (reachability evidence) ----
const mainMod = Process.mainModule || Process.enumerateModules()[0];
const base = mainMod.base;
for (const name in HOOKS) {
  try {
    const a = ptr(HOOKS[name]);
    let target;
    if (Process.platform === 'windows') {
      const pe = base.add(base.add(0x3c).readU32());
      const is64 = pe.add(0x18).readU16() === 0x20b;
      const imageBase = is64 ? pe.add(0x30).readPointer() : ptr(pe.add(0x34).readU32());
      target = a.sub(imageBase).add(base);          // survives ASLR
    } else {
      target = (base.add(16).readU16() === 2) ? a : base.add(a);   // ET_EXEC vs PIE
    }
    Interceptor.attach(target, { onEnter() { emit('hit', { name: name }); } });
  } catch (e) { emit('hook_error', { name: name, err: String(e) }); }
}

// ---- API hooks ----
if (Process.platform === 'windows') {
  const WR = 0x50000000;   // GENERIC_WRITE | GENERIC_ALL
  ['CreateFileW', 'CreateFileA'].forEach(n => attach('kernel32.dll', n, {
    onEnter(args) {
      const w = n.endsWith('W');
      const path = rs(args[0], w);
      if (path !== null) emit(n, { path: path, write: ((args[1].toInt32() >>> 0) & WR) !== 0 });
    }}));
  ['RegCreateKeyExW', 'RegCreateKeyExA', 'RegSetValueExW', 'RegSetValueExA'].forEach(n => attach('advapi32.dll', n, {
    onEnter(args) { emit(n, { name: rs(args[1], n.endsWith('W')) }); }}));
  attach('kernel32.dll', 'CreateProcessW', { onEnter(args) { emit('CreateProcessW', { app: rs(args[0], true), cmd: rs(args[1], true) }); }});
  attach('kernel32.dll', 'CreateProcessA', { onEnter(args) { emit('CreateProcessA', { app: rs(args[0], false), cmd: rs(args[1], false) }); }});
  attach('kernel32.dll', 'DeleteFileW', { onEnter(args) { emit('DeleteFileW', { path: rs(args[0], true) }); }});
  attach('kernel32.dll', 'GetEnvironmentVariableW', { onEnter(args) { emit('GetEnvironmentVariableW', { name: rs(args[0], true) }); }});
  ['ws2_32.dll'].forEach(m => ['connect', 'WSAConnect', 'send', 'sendto'].forEach(n => attach(m, n, { onEnter() { emit('NETWORK_' + n, {}); }})));
  // CRT getenv: module may load after spawn, so retry briefly
  const done = {}; let tries = 0;
  const t = setInterval(() => {
    tries++;
    ['msvcrt.dll', 'ucrtbase.dll'].forEach(m => {
      if (!done[m] && Process.findModuleByName(m))
        done[m] = attach(m, 'getenv', { onEnter(args) { emit('getenv', { name: rs(args[0], false) }); }});
    });
    if (tries > 200) clearInterval(t);
  }, 10);
} else {
  const W = 0x1 | 0x2 | 0x40 | 0x200;   // O_WRONLY|O_RDWR|O_CREAT|O_TRUNC
  attach(null, 'open',   { onEnter(a) { emit('open',   { path: rs(a[0]), write: (a[1].toInt32() & W) !== 0 }); }});
  attach(null, 'openat', { onEnter(a) { emit('openat', { path: rs(a[1]), write: (a[2].toInt32() & W) !== 0 }); }});
  attach(null, 'fopen',  { onEnter(a) { const m = rs(a[1]) || ''; emit('fopen', { path: rs(a[0]), write: /[wa+]/.test(m) }); }});
  attach(null, 'unlink', { onEnter(a) { emit('unlink', { path: rs(a[0]) }); }});
  attach(null, 'execve', { onEnter(a) { emit('execve', { app: rs(a[0]) }); }});
  attach(null, 'getenv', { onEnter(a) { emit('getenv', { name: rs(a[0]) }); }});
  attach(null, 'connect', { onEnter() { emit('NETWORK_connect', {}); }});
}
"""


def write_json_atomic(path, obj):
    """Write via temp file + rename so a watcher/host never reads half a file."""
    tmp = path + ".tmp"
    with open(tmp, "w", encoding="utf-8") as fh:
        json.dump(obj, fh, indent=2)
    try:
        os.replace(tmp, path)
    except OSError:                      # some shared folders refuse rename-over
        with open(path, "w", encoding="utf-8") as fh:
            json.dump(obj, fh, indent=2)
        try: os.remove(tmp)
        except OSError: pass


def load_json(path):
    with open(path, encoding="utf-8-sig") as fh:   # utf-8-sig: PowerShell/Notepad add a BOM
        return json.load(fh)


def normalize_job(raw, root):
    """Validate the job, expand variables, fill defaults. Raises ValueError with a clear message."""
    ev = lambda s: os.path.expandvars(str(s))
    for k in ("case_id", "binary"):
        if not raw.get(k):
            raise ValueError("job is missing required field '%s'" % k)
    j = dict(raw)
    j["job_id"] = str(j.get("job_id") or j["case_id"])
    m = re.match(r"(case\d+)", j["case_id"])
    j["case_dir"] = j.get("case_dir") or (m.group(1) if m else j["case_id"])
    b = ev(j["binary"])
    j["binary"] = b if os.path.isabs(b) else os.path.join(root, b)
    if not os.path.isfile(j["binary"]):
        raise ValueError("binary not found: %s" % j["binary"])
    j["args"] = [ev(a) for a in (j.get("args") or [])]
    j["env"] = {str(k): ev(v) for k, v in (j.get("env") or {}).items()}
    j["env_unset"] = [str(k) for k in (j.get("env_unset") or [])]
    for k in ("pre_create_files", "pre_delete_files", "expect_paths"):
        j[k] = [ev(p) for p in (j.get(k) or [])]
    j["hook_addresses"] = dict(j.get("hook_addresses") or {})
    for name, addr in j["hook_addresses"].items():
        try: int(str(addr), 0)
        except ValueError: raise ValueError("hook '%s' has a bad address: %r" % (name, addr))
    j["timeout"] = float(j.get("timeout", 30))
    j["output_name"] = j.get("output_name") or "frida.json"
    j["cwd"] = ev(j["cwd"]) if j.get("cwd") else None
    unexpanded = [p for p in j["pre_create_files"] + j["pre_delete_files"] + j["expect_paths"] if "%" in p]
    j["_warnings"] = ["variable not expanded in: " + p for p in unexpanded]
    return j


def path_state(p):
    try:
        st = os.stat(p)
        with open(p, "rb") as fh:
            return {"exists": True, "size": st.st_size, "sha256": hashlib.sha256(fh.read()).hexdigest()}
    except OSError:
        return {"exists": False, "size": None, "sha256": None}


def build_facts(events, job, timed_out):
    f = {"files_opened": set(), "files_written": set(), "registry_writes": set(),
         "processes": [], "env_queries": set(), "api_calls": set(),
         "function_hits": {k: 0 for k in job.get("hook_addresses", {})},
         "function_hit_order": [], "network_attempts": [], "hook_errors": []}
    for e in events:
        api = e.get("api", "")
        if api == "hit":
            n = e["name"]
            f["function_hits"][n] = f["function_hits"].get(n, 0) + 1
            if len(f["function_hit_order"]) < 200:
                f["function_hit_order"].append(n)
            continue
        if api == "hook_error":
            f["hook_errors"].append(e); continue
        f["api_calls"].add(api)
        p = e.get("path")
        if p and not p.lower().startswith(IGNORE_PREFIXES):
            f["files_opened"].add(p)
            if e.get("write") or api in ("DeleteFileW", "unlink"):
                f["files_written"].add(p)
        if api.startswith("Reg"):
            # RegCreateKeyEx reports a registry SUBKEY, RegSetValueEx reports a VALUE NAME. Keep them apart: a value name alone is not a path.
            kind = "key" if api.startswith("RegCreateKey") else "value"
            f["registry_writes"].add("%s:%s" % (kind, e.get("name") or ""))
        if api.startswith(("CreateProcess", "execve")):
            f["processes"].append(e.get("cmd") or e.get("app") or "")
        if api in ("GetEnvironmentVariableW", "getenv") and e.get("name"):
            f["env_queries"].add(e["name"])
        if api.startswith("NETWORK_"):
            f["network_attempts"].append(api)
    out = {k: (sorted(v) if isinstance(v, set) else v) for k, v in f.items()}
    out["timed_out"] = timed_out
    out["paths_exist"] = {p: os.path.exists(p) for p in job.get("expect_paths", [])}
    out["paths_state"] = {p: path_state(p) for p in job.get("expect_paths", [])}
    out["limitations"] = ["files_written means a file was opened for writing; it is not proof that bytes were written. Use paths_state (size, sha256) to confirm the resulting file.",
                          "registry_writes entries are labelled key: (subkey created or opened) or value: (value name set); a value name alone is not a registry path.",
                          "a function or event that was not observed in this run says nothing about other inputs, environments, or runs."]
    return out


def run_job(raw_job, root):
    root = os.path.abspath(root)
    job = normalize_job(raw_job, root)
    for p in job["pre_delete_files"]:
        try: os.remove(p)
        except FileNotFoundError: pass
    for p in job["pre_create_files"]:
        os.makedirs(os.path.dirname(p) or ".", exist_ok=True)
        open(p, "a").close()

    env = dict(os.environ)
    env.update(job["env"])
    for k in job["env_unset"]:
        env.pop(k, None)

    events, stdout = [], []
    device = frida.get_local_device()
    device.on("output", lambda pid, fd, data: stdout.append(data))
    kw = {"argv": [job["binary"]] + job["args"], "envp": env, "stdio": "pipe"}
    if job["cwd"]:
        kw["cwd"] = job["cwd"]
    t0 = time.time()
    pid = device.spawn(job["binary"], **kw)
    session = device.attach(pid)
    gone = threading.Event()
    session.on("detached", lambda *a: gone.set())

    def on_msg(m, d):
        if m["type"] == "send":
            if len(events) < MAX_EVENTS:
                events.append(m["payload"])
        else:
            print("[frida]", m, file=sys.stderr)

    script = session.create_script(JS.replace("__HOOKS__", json.dumps(job["hook_addresses"])))
    script.on("message", on_msg)
    script.load()
    device.resume(pid)                     # script is loaded BEFORE the first instruction runs
    timed_out = not gone.wait(job["timeout"])
    if timed_out:
        try: device.kill(pid)
        except Exception: pass
    time.sleep(0.5)                        # let the last messages arrive

    facts = build_facts(events, job, timed_out)
    facts["stdout"] = b"".join(stdout).decode("utf-8", "replace")[:4000]
    facts["duration_s"] = round(time.time() - t0, 2)
    facts["warnings"] = job["_warnings"]
    evidence = {"case_id": raw_job["case_id"], "tool": "frida", "job_id": job["job_id"],
                "run_info": {"frida": frida.__version__, "platform": platform.platform(),
                             "binary": job["binary"], "args": job["args"],
                             "env_added": job["env"], "env_unset": job["env_unset"]},
                "facts": facts}
    out_dir = os.path.join(root, "evidence", job["case_dir"])
    os.makedirs(out_dir, exist_ok=True)
    out = os.path.join(out_dir, job["output_name"])
    write_json_atomic(out, evidence)
    return out


if __name__ == "__main__":
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("job")
    ap.add_argument("--root", default=os.getcwd())
    a = ap.parse_args()
    try:
        print("wrote", run_job(load_json(a.job), a.root))
    except Exception as e:
        print("ERROR:", e, file=sys.stderr)
        sys.exit(1)
