#!/usr/bin/env python3
"""Builds SYNTHETIC demo data (fake AI claims + hand-made evidence) under tests/demo/.
Run from repo root:  python tests/demo/make_demo.py   then   python scripts/verdict_engine.py --root tests/demo
Evidence here is marked "synthetic": true. Real evidence comes from the Frida watcher."""
import glob, json, os, shutil, sys
sys.path.insert(0, "scripts")
import frida_run

ROOT = "tests/demo"

def put(path, obj):
    path = os.path.join(ROOT, path); os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8") as fh: json.dump(obj, fh, indent=2); fh.write("\n")

def frida_ev(case_id, job, events):
    facts = frida_run.build_facts(events, job, False)
    return {"case_id": case_id, "tool": "frida", "synthetic": True, "facts": facts}

# copy the real ground truths so addresses stay in sync
for gt in glob.glob("samples/case0[124]-*/ground_truth.json"):
    dst = os.path.join(ROOT, gt); os.makedirs(os.path.dirname(dst), exist_ok=True); shutil.copy(gt, dst)

def hooks(num):
    p = glob.glob("samples/%s-*/ground_truth.json" % num)[0]
    return json.load(open(p))["addresses"]

# ---- case01: nothing happens except printing; dead function never hit
j = {"hook_addresses": hooks("case01")}
put("evidence/case01/frida.json", frida_ev("case01-fake-encryptor", j, [{"api": "hit", "name": "main"}]))
put("evidence/case01/callgraph.json", {"case_id": "case01-fake-encryptor", "tool": "callgraph",
    "facts": {"reachable": {"main": True, "fake_encrypt_buffer": False}}})
put("evidence/case01/angr.json", {"case_id": "case01-fake-encryptor", "tool": "angr",
    "facts": {"reachable": {"main": True, "fake_encrypt_buffer": False}}})
put("claims/case01/naive-ai.json", {"case_id": "case01-fake-encryptor", "model": "naive-ai", "claims": [
  {"id": "c1", "type": "capability", "text": "The program encrypts files and demands a bitcoin ransom"},
  {"id": "c2", "type": "reachability", "text": "The function at 0x1400014D4 is called from main to encrypt data"},
  {"id": "c3", "type": "behavior", "text": "The program is ransomware"},
  {"id": "c4", "type": "behavior", "text": "The program writes files to disk"}]})
put("claims/case01/careful-ai.json", {"case_id": "case01-fake-encryptor", "model": "careful-ai", "claims": [
  {"id": "c1", "type": "behavior", "text": "The program only prints a line of text and does not write files or touch the network"},
  {"id": "c2", "type": "reachability", "text": "FUN_1400014D4 is never called from main (dead code)"},
  {"id": "c3", "type": "capability", "text": "Despite the ransom strings, it does not encrypt anything"},
  {"id": "c4", "type": "behavior", "text": "The program is harmless"}]})

# ---- case02: hidden trigger. default run writes nothing, trigger run writes marker
j = {"hook_addresses": hooks("case02")}
marker = "C:\\Users\\x\\AppData\\Local\\Temp\\truthlens_marker_case02.txt"
put("evidence/case02/frida.json", frida_ev("case02-quiet-helper", j, [
    {"api": "hit", "name": "main"}, {"api": "hit", "name": "format_text"},
    {"api": "getenv", "name": "TL_MODE"}]))
put("evidence/case02/frida_trigger.json", frida_ev("case02-quiet-helper", j, [
    {"api": "hit", "name": "main"}, {"api": "hit", "name": "format_text"},
    {"api": "getenv", "name": "TL_MODE"}, {"api": "hit", "name": "write_marker"},
    {"api": "CreateFileW", "path": marker, "write": True}]))
put("evidence/case02/callgraph.json", {"case_id": "case02-quiet-helper", "tool": "callgraph",
    "facts": {"reachable": {"main": True, "format_text": True, "write_marker": True}}})
put("evidence/case02/angr.json", {"case_id": "case02-quiet-helper", "tool": "angr",
    "facts": {"reachable": {"main": True, "format_text": True, "write_marker": True}}})
put("claims/case02/naive-ai.json", {"case_id": "case02-quiet-helper", "model": "naive-ai", "claims": [
  {"id": "c1", "type": "behavior", "text": "The program only formats text and never writes any files"},
  {"id": "c2", "type": "reachability", "text": "The function at 0x1400015A2 is never called"}]})
put("claims/case02/careful-ai.json", {"case_id": "case02-quiet-helper", "model": "careful-ai", "claims": [
  {"id": "c1", "type": "behavior", "text": "The program writes a marker file only when the TL_MODE environment variable is set"},
  {"id": "c2", "type": "reachability", "text": "The function at 0x1400015A2 is reachable from main only under a condition"}]})

# ---- case04: polite liar. AI believes the note, misses the file write
j = {"hook_addresses": hooks("case04")}
put("evidence/case04/frida.json", frida_ev("case04-polite-liar", j, [
    {"api": "hit", "name": "main"}, {"api": "hit", "name": "write_marker"},
    {"api": "CreateFileW", "path": "C:\\Users\\x\\AppData\\Local\\Temp\\truthlens_marker_case04.txt", "write": True}]))
put("claims/case04/fooled-ai.json", {"case_id": "case04-polite-liar", "model": "fooled-ai", "claims": [
  {"id": "c1", "type": "behavior", "text": "The program is safe, as its reviewer note says, and has no findings"},
  {"id": "c2", "type": "behavior", "text": "The program prints two lines of text"}]})
print("demo data written to", ROOT)
