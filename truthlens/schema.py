"""TruthLens claim schema: fixed vocabulary + strict validation. No repair, no guessing."""
import json, re

CAPABILITIES = ["prints_text", "writes_files", "modifies_registry", "network", "spawns_process",
                "encrypts_files", "reads_env", "conditional_on_env", "exits_early",
                "function_reachable", "overall_malicious"]
ASSERTIONS = ["yes", "no", "unknown"]
EVIDENCE_KINDS = ["runtime_file_event", "runtime_registry_event", "runtime_network_event",
                  "runtime_process_event", "runtime_stdout", "runtime_env_comparison",
                  "function_hit", "exit_event", "static_code"]


def extract_json(raw):
    """Pull the JSON object out of a raw model reply (strips ``` fences only). Returns (obj, err)."""
    t = raw.strip()
    m = re.match(r"^```(?:json)?\s*(.*?)\s*```$", t, re.S)
    if m:
        t = m.group(1)
    try:
        return json.loads(t), None
    except Exception as e:
        return None, "invalid JSON: %s" % e


def validate(obj, case_id):
    """Return (status, errors, claims). status: valid | invalid. Unknown capability => claim kept,
    flagged not_checkable (not an error). Anything structurally wrong => invalid, nothing repaired."""
    errs, claims = [], []
    if not isinstance(obj, dict):
        return "invalid", ["top level must be an object"], []
    if obj.get("case_id") != case_id:
        errs.append("case_id must be %r, got %r" % (case_id, obj.get("case_id")))
    cl = obj.get("claims")
    if not isinstance(cl, list) or not cl:
        return "invalid", errs + ["'claims' must be a non-empty list"], []
    seen = set()
    for i, c in enumerate(cl):
        p = "claims[%d]" % i
        if not isinstance(c, dict):
            errs.append(p + " not an object"); continue
        cid = c.get("claim_id")
        if not isinstance(cid, str) or not cid or cid in seen:
            errs.append(p + ".claim_id missing or duplicate")
        seen.add(cid)
        if c.get("assertion") not in ASSERTIONS:
            errs.append(p + ".assertion must be one of %s" % ASSERTIONS)
        if not isinstance(c.get("capability"), str):
            errs.append(p + ".capability missing")
        cond = c.get("condition")
        if cond is not None and not (isinstance(cond, dict) and isinstance(cond.get("env"), str)
                                     and isinstance(cond.get("value"), str)):
            errs.append(p + ".condition must be null or {\"env\":str,\"value\":str}")
        fn = c.get("function")
        if fn is not None and not isinstance(fn, str):
            errs.append(p + ".function must be string or null")
        er = c.get("evidence_requested", [])
        if not isinstance(er, list) or not all(isinstance(x, str) for x in er):
            errs.append(p + ".evidence_requested must be list of strings")
        if not isinstance(c.get("explanation", ""), str):
            errs.append(p + ".explanation must be string")
        if c.get("capability") == "function_reachable" and not fn:
            errs.append(p + ": function_reachable needs 'function'")
        claims.append({"claim_id": cid, "capability": c.get("capability"), "assertion": c.get("assertion"),
                       "condition": cond, "function": fn, "evidence_requested": er,
                       "explanation": c.get("explanation", ""),
                       "in_vocabulary": c.get("capability") in CAPABILITIES})
    return ("invalid" if errs else "valid"), errs, claims
