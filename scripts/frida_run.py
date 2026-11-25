#!/usr/bin/env python3
"""TruthLens Frida runner. Owner: Ania.

Usage:  python frida_run.py path/to/job.json [--root REPO_ROOT]
Runs one sample under Frida and writes evidence/<case_id>/<output_name> (default frida.json).
Only runs our own harmless samples. Works on Windows (PE) and Linux (ELF).
"""
import argparse, json, os, sys, threading, time
import frida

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

def build_facts(events, job, timed_out):
    f = {"files_opened": set(), "files_written": set(), "registry_writes": set(),
         "processes": [], "env_queries": set(), "api_calls": set(),
         "function_hits": {k: 0 for k in job.get("hook_addresses", {})},
         "network_attempts": [], "hook_errors": []}
    for e in events:
        api = e.get("api", "")
        if api == "hit":
            f["function_hits"][e["name"]] = f["function_hits"].get(e["name"], 0) + 1
            continue
        if api == "hook_error":
            f["hook_errors"].append(e); continue
        f["api_calls"].add(api)
        p = e.get("path")
        if p and not p.lower().startswith(("c:\\windows", "\\\\?\\c:\\windows", "/proc", "/sys", "/etc/ld", "/lib", "/usr/lib")):
            f["files_opened"].add(p)
            if e.get("write") or api in ("DeleteFileW", "unlink"):
                f["files_written"].add(p)
        if api.startswith("Reg"):
            f["registry_writes"].add(e.get("name") or "")
        if api.startswith(("CreateProcess", "execve")):
            f["processes"].append(e.get("cmd") or e.get("app") or "")
        if api in ("GetEnvironmentVariableW", "getenv") and e.get("name"):
            f["env_queries"].add(e["name"])
        if api.startswith("NETWORK_"):
            f["network_attempts"].append(api)
    out = {k: (sorted(v) if isinstance(v, set) else v) for k, v in f.items()}
    out["timed_out"] = timed_out
    out["paths_exist"] = {p: os.path.exists(p) for p in job.get("expect_paths", [])}
    return out

def run_job(job, root):
    binary = job["binary"]
    if not os.path.isabs(binary):
        binary = os.path.join(root, binary)
    for p in job.get("pre_create_files", []):
        os.makedirs(os.path.dirname(p) or ".", exist_ok=True)
        open(p, "a").close()
    events = []
    device = frida.get_local_device()
    kw = {"argv": [binary] + job.get("args", [])}
    if job.get("env"):
        kw["env"] = job["env"]
    pid = device.spawn(binary, **kw)
    session = device.attach(pid)
    gone = threading.Event()
    session.on("detached", lambda *a: gone.set())
    src = JS.replace("__HOOKS__", json.dumps(job.get("hook_addresses", {})))
    script = session.create_script(src)
    script.on("message", lambda m, d: events.append(m["payload"]) if m["type"] == "send" else print("[frida]", m, file=sys.stderr))
    script.load()
    device.resume(pid)
    timed_out = not gone.wait(job.get("timeout", 30))
    if timed_out:
        try: device.kill(pid)
        except Exception: pass
    time.sleep(0.5)
    evidence = {"case_id": job["case_id"], "tool": "frida", "job_id": job.get("job_id", ""),
                "facts": build_facts(events, job, timed_out)}
    out_dir = os.path.join(root, "evidence", job["case_id"])
    os.makedirs(out_dir, exist_ok=True)
    out = os.path.join(out_dir, job.get("output_name", "frida.json"))
    with open(out, "w") as fh:
        json.dump(evidence, fh, indent=2)
    return out

if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("job")
    ap.add_argument("--root", default=os.getcwd())
    a = ap.parse_args()
    print("wrote", run_job(json.load(open(a.job)), a.root))
