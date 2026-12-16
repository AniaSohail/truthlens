from __future__ import annotations

import hashlib
import json
import re
import subprocess
from datetime import datetime
from pathlib import Path
from typing import Any

import streamlit as st

# TruthLens — evidence-led binary capability investigation
ROOT = Path(__file__).resolve().parent.parent
ASSESS_DIR = ROOT / "assessment"
EVIDENCE_DIR = ROOT / "evidence"
SAMPLES_DIR = ROOT / "samples"
CLAIMS_DIR = ROOT / "claims"
VERDICTS_DIR = ROOT / "verdicts"
RULES_DIR = ROOT / "rules"

st.set_page_config(
    page_title="TruthLens | Binary Investigation",
    page_icon="◈",
    layout="wide",
    initial_sidebar_state="expanded",
)

# ---------- Visual system ----------
st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=DM+Mono:wght@400;500&family=DM+Sans:wght@400;500;600;700;800&family=Manrope:wght@500;600;700;800&display=swap');
:root {
  --paper:#f5f3ee; --surface:#fffefa; --ink:#20231f; --muted:#74786f;
  --line:#e5e2d9; --green:#28664f; --green-bg:#e6f0e9;
  --amber:#93601b; --amber-bg:#f7eedc; --red:#a2473f; --red-bg:#f6e8e5;
  --violet:#66548a; --violet-bg:#eeeaf5; --slate:#58616a; --slate-bg:#edf0f1;
}
html, body, [class*="css"] { font-family:'DM Sans',sans-serif; color:var(--ink); }
.stApp { background:var(--paper); }
[data-testid="stHeader"] { background:rgba(245,243,238,.92); }
[data-testid="stSidebar"] { background:#eeece5; border-right:1px solid var(--line); }
[data-testid="stSidebar"] > div { padding-top:1.2rem; }
.block-container { padding-top:1.65rem; padding-bottom:3rem; max-width:1500px; }
h1,h2,h3 { font-family:'Manrope',sans-serif !important; letter-spacing:-.035em; color:var(--ink); }
h1 { font-size:2.25rem !important; font-weight:800 !important; }
h2 { font-size:1.48rem !important; font-weight:800 !important; }
h3 { font-size:1.05rem !important; font-weight:800 !important; }
p,li { line-height:1.55; }
small,.muted { color:var(--muted); }
code,.mono { font-family:'DM Mono',monospace !important; }
[data-testid="stMetric"] { background:var(--surface); border:1px solid var(--line); border-radius:13px; padding:14px 16px; }
[data-testid="stMetricLabel"] { color:var(--muted); font-size:.76rem; font-weight:700; }
[data-testid="stMetricValue"] { font-family:'Manrope',sans-serif; font-size:1.8rem; font-weight:800; }
.stButton > button { border-radius:9px; border:1px solid #d9d6cc; background:var(--surface); color:var(--ink); font-weight:700; }
.stButton > button:hover { border-color:#7e8d80; color:var(--green); }
div[data-testid="stSelectbox"] label, div[data-testid="stTextInput"] label { font-weight:700; }
hr { border-color:var(--line); }
.hero { background:#222923; color:#f7f5ef; border-radius:18px; padding:25px 28px; margin:0 0 22px 0; position:relative; overflow:hidden; }
.hero:after { content:""; position:absolute; width:240px; height:240px; border:1px solid rgba(255,255,255,.12); border-radius:50%; right:-40px; top:-120px; box-shadow:0 0 0 30px rgba(255,255,255,.025),0 0 0 65px rgba(255,255,255,.02); }
.hero-kicker { color:#b8c7b9; font-family:'DM Mono',monospace; font-size:.72rem; letter-spacing:.12em; text-transform:uppercase; }
.hero-title { font-family:'Manrope',sans-serif; font-size:1.9rem; font-weight:800; letter-spacing:-.04em; margin:.35rem 0; color:#fffefa; }
.hero-sub { color:#d0d5cd; max-width:760px; font-size:.94rem; }
.hero-mark { position:absolute; right:28px; bottom:17px; font-family:'DM Mono',monospace; color:#b7c8b7; font-size:.75rem; }
.eyebrow { font-family:'DM Mono',monospace; text-transform:uppercase; letter-spacing:.1em; font-size:.68rem; color:var(--muted); font-weight:500; margin-bottom:6px; }
.panel { background:var(--surface); border:1px solid var(--line); border-radius:14px; padding:17px 18px; margin-bottom:12px; }
.panel-tight { background:var(--surface); border:1px solid var(--line); border-radius:12px; padding:13px 15px; }
.case-card { background:var(--surface); border:1px solid var(--line); border-radius:14px; padding:17px; min-height:150px; }
.case-id { font-family:'DM Mono',monospace; color:var(--muted); font-size:.69rem; letter-spacing:.05em; }
.case-name { font-family:'Manrope',sans-serif; font-weight:800; font-size:1.08rem; margin:.3rem 0 .5rem; }
.finding { font-size:.88rem; color:#3f463f; line-height:1.45; }
.pill { display:inline-block; border-radius:30px; padding:3px 9px; font-size:.69rem; font-weight:800; margin:2px 4px 2px 0; }
.pill-green { background:var(--green-bg); color:var(--green); }
.pill-amber { background:var(--amber-bg); color:var(--amber); }
.pill-red { background:var(--red-bg); color:var(--red); }
.pill-violet { background:var(--violet-bg); color:var(--violet); }
.pill-slate { background:var(--slate-bg); color:var(--slate); }
.state-grid { display:grid; grid-template-columns:repeat(4,minmax(0,1fr)); gap:8px; margin:10px 0 15px; }
.state-cell { background:#f7f6f1; border:1px solid var(--line); border-radius:10px; padding:11px; min-height:78px; }
.state-name { color:var(--muted); font-size:.69rem; font-weight:700; text-transform:uppercase; letter-spacing:.06em; }
.state-value { font-family:'Manrope',sans-serif; font-size:.94rem; font-weight:800; margin-top:7px; }
.path-node { border:1px solid var(--line); border-radius:10px; background:#faf9f5; padding:11px 13px; margin:5px 0; }
.path-node strong { font-size:.87rem; }
.path-connector { color:#9a9b91; padding-left:20px; font-family:'DM Mono',monospace; font-size:.75rem; }
.evidence-id { font-family:'DM Mono',monospace; font-size:.72rem; color:var(--violet); }
.notice { border-left:3px solid #b58a48; background:#faf4e8; padding:11px 14px; border-radius:0 9px 9px 0; color:#59492f; font-size:.86rem; }
.good-note { border-left:3px solid #52866b; background:#edf4ee; padding:11px 14px; border-radius:0 9px 9px 0; color:#315b43; font-size:.86rem; }
.empty-state { border:1px dashed #c9c6bb; border-radius:12px; padding:22px; text-align:center; color:var(--muted); background:#faf9f5; }
div[data-testid="stDataFrame"] { border:1px solid var(--line); border-radius:10px; overflow:hidden; }
[data-testid="stExpander"] { background:var(--surface); border:1px solid var(--line); border-radius:10px; }
footer { visibility:hidden; }
@media(max-width:850px){ .state-grid{grid-template-columns:repeat(2,minmax(0,1fr));}.hero-mark{display:none;} }
</style>
""", unsafe_allow_html=True)

# ---------- Data helpers ----------
def read_json(path: Path) -> Any:
    try:
        return json.loads(path.read_text(encoding="utf-8"))
    except Exception:
        return None

def as_list(value: Any) -> list:
    if value is None or value == "":
        return []
    return value if isinstance(value, list) else [value]

def get_cases() -> list[dict]:
    cases = []
    if ASSESS_DIR.exists():
        for path in sorted(ASSESS_DIR.glob("case*.json")):
            data = read_json(path)
            if isinstance(data, dict) and data.get("case_id"):
                data["_path"] = str(path)
                cases.append(data)
    return cases

def case_name(case: dict) -> str:
    return case.get("case_id", "unknown-case").replace("case", "Case ", 1).replace("-", " ").title()

def case_folder(case_id: str) -> str:
    return case_id.split("-", 1)[0]

def evidence_path(rel: str) -> Path:
    return (ROOT / rel.replace("/", "\\")).resolve()

def load_run(case_id: str, run_name: str) -> dict | None:
    folder = EVIDENCE_DIR / case_folder(case_id)
    candidates = list(folder.glob("*.json")) if folder.exists() else []
    key = run_name.lower().replace("_", "-")
    for p in candidates:
        stem = p.stem.lower().replace("_", "-")
        if key in stem or stem in key:
            data = read_json(p)
            if isinstance(data, dict):
                data["_file"] = str(p)
                return data
    # Assessment run names may not match the evidence filename exactly.
    for p in candidates:
        data = read_json(p)
        if isinstance(data, dict) and data.get("job_id", "").lower() == run_name.lower():
            data["_file"] = str(p)
            return data
    return None

def all_assessments(case: dict) -> list[dict]:
    return as_list(case.get("assessments"))

def states_of(item: dict) -> list[str]:
    return [str(s).lower() for s in as_list(item.get("states"))]

def state_label(state: str) -> tuple[str, str]:
    mapping = {
        "implemented": ("Implemented", "pill-green"),
        "reachable": ("Reachable", "pill-violet"),
        "conditional": ("Conditional", "pill-amber"),
        "observed": ("Observed", "pill-green"),
        "unverified": ("Unverified", "pill-amber"),
        "indicator_only": ("Indicator only", "pill-violet"),
        "not_observed": ("Not observed", "pill-slate"),
        "unsupported": ("Unsupported", "pill-slate"),
    }
    return mapping.get(state, (state.replace("_", " ").title(), "pill-slate"))

def pill(state: str) -> str:
    label, css = state_label(state)
    return f'<span class="pill {css}">{label}</span>'

def flatten_text(value: Any) -> str:
    if isinstance(value, str):
        return value
    if isinstance(value, list):
        return "; ".join(flatten_text(v) for v in value if v not in (None, ""))
    if isinstance(value, dict):
        return "; ".join(f"{k}: {flatten_text(v)}" for k, v in value.items() if v not in (None, "", [], {}))
    return "" if value is None else str(value)

def run_records(item: dict) -> list[dict]:
    return [r for r in as_list(item.get("runs")) if isinstance(r, dict)]

def get_run_name(record: dict) -> str:
    return str(record.get("run") or record.get("job_id") or "unnamed run")

def evidence_records(cases: list[dict]) -> list[dict]:
    rows = []
    for case in cases:
        for item in all_assessments(case):
            for record in run_records(item):
                for ref in as_list(record.get("evidence")):
                    rows.append({
                        "case": case.get("case_id"),
                        "capability": item.get("capability", "Unnamed capability"),
                        "run": get_run_name(record),
                        "function": item.get("function") or "Not identified",
                        "state": ", ".join(states_of(item)) or "Not classified",
                        "valid negative evidence": record.get("valid_for_negative_evidence"),
                        "evidence reference": str(ref),
                    })
            for ref in as_list(item.get("evidence")):
                rows.append({
                    "case": case.get("case_id"),
                    "capability": item.get("capability", "Unnamed capability"),
                    "run": "Assessment reference",
                    "function": item.get("function") or "Not identified",
                    "state": ", ".join(states_of(item)) or "Not classified",
                    "valid negative evidence": None,
                    "evidence reference": str(ref),
                })
    return rows

def capability_summary(cases: list[dict]) -> dict:
    counts = {k: 0 for k in ["implemented", "reachable", "conditional", "observed", "unverified", "indicator_only"]}
    total = invalid = 0
    for case in cases:
        for item in all_assessments(case):
            total += 1
            for s in states_of(item):
                if s in counts:
                    counts[s] += 1
            for run in run_records(item):
                if run.get("valid_for_negative_evidence") is False:
                    invalid += 1
    return {"total": total, "invalid_runs": invalid, **counts}

def finding_sentence(item: dict) -> str:
    states = states_of(item)
    cap = item.get("capability", "Capability")
    if "observed" in states:
        return f"{cap}: a runtime effect was recorded."
    if "implemented" in states and "unverified" in states:
        return f"{cap}: a function is identified, but runtime behaviour remains unverified."
    if "indicator_only" in states:
        return f"{cap}: static indicators were found; an implementing function was not established."
    return f"{cap}: evidence is incomplete; see the case record."

def safe_read_text(path: Path, limit: int = 18000) -> str:
    try:
        return path.read_text(encoding="utf-8", errors="replace")[:limit]
    except Exception:
        return ""

# ---------- Navigation state ----------
cases = get_cases()
if not cases:
    st.error(f"No assessment JSON files found in: {ASSESS_DIR}")
    st.stop()

case_by_id = {c["case_id"]: c for c in cases}
case_ids = list(case_by_id)
case_names = {c["case_id"]: case_name(c) for c in cases}

with st.sidebar:
    st.markdown("## ◈ TruthLens")
    st.caption("BINARY CAPABILITY INVESTIGATION")
    st.divider()
    page = st.radio(
        "WORKSPACE",
        ["Investigation Board", "Case Investigation", "Evidence Ledger", "Analyze a Binary", "Method & Limits"],
        label_visibility="visible",
    )
    st.divider()
    st.markdown("**Investigation scope**")
    st.caption(f"{len(cases)} assessment files")
    st.caption(f"{sum(len(all_assessments(c)) for c in cases)} capability assessments")
    st.caption("Static + dynamic evidence")
    st.markdown("---")
    st.caption("TruthLens does not equate a string, function, or single runtime event with complete program behaviour.")

summary = capability_summary(cases)

# ---------- Header ----------
st.markdown("""
<div class="hero">
  <div class="hero-kicker">Reverse engineering · Evidence-led analysis</div>
  <div class="hero-title">See what the binary can do.<br>Know what the evidence proves.</div>
  <div class="hero-sub">TruthLens connects static indicators, identified functions, execution observations, and evidence quality into one investigation. Findings stay separate from assumptions.</div>
  <div class="hero-mark">TL / INVESTIGATIONS</div>
</div>
""", unsafe_allow_html=True)

# ---------- Board ----------
if page == "Investigation Board":
    st.markdown("### Investigation board")
    st.caption("A cross-case view of what has been established, what has been observed, and where the evidence still has gaps.")
    m1, m2, m3, m4 = st.columns(4)
    m1.metric("Cases", len(cases))
    m2.metric("Capabilities", summary["total"])
    m3.metric("Observed effects", summary["observed"])
    m4.metric("Runs excluded from negative evidence", summary["invalid_runs"])

    st.markdown("#### Case files")
    cols = st.columns(min(3, len(cases)))
    for i, case in enumerate(cases):
        with cols[i % len(cols)]:
            items = all_assessments(case)
            observed = sum("observed" in states_of(x) for x in items)
            gaps = sum(any(s in states_of(x) for s in ["unverified"]) for x in items)
            st.markdown('<div class="case-card">', unsafe_allow_html=True)
            st.markdown(f'<div class="case-id">{case["case_id"].upper()}</div>', unsafe_allow_html=True)
            st.markdown(f'<div class="case-name">{case_names[case["case_id"]]}</div>', unsafe_allow_html=True)
            st.markdown(f'<div class="finding">{len(items)} capability assessment(s) · {observed} with observed effects · {gaps} unresolved</div>', unsafe_allow_html=True)
            st.markdown("<div style='height:10px'></div>", unsafe_allow_html=True)
            st.markdown("".join(pill(s) for s in sorted({s for x in items for s in states_of(x)})), unsafe_allow_html=True)
            st.markdown("</div>", unsafe_allow_html=True)
            if st.button("Open investigation →", key=f"open_{case['case_id']}", use_container_width=True):
                st.session_state["selected_case"] = case["case_id"]
                st.session_state["page_override"] = "Case Investigation"
                st.rerun()

    st.markdown("#### Capability evidence matrix")
    matrix = []
    for case in cases:
        for item in all_assessments(case):
            states = states_of(item)
            runs = run_records(item)
            matrix.append({
                "Case": case_names[case["case_id"]],
                "Capability": item.get("capability", "Unnamed"),
                "Function": item.get("function") or "—",
                "Implemented": "●" if "implemented" in states else "—",
                "Reachability": "●" if "reachable" in states else "?" if item.get("static_reachability", {}).get("value") is None else str(item.get("static_reachability", {}).get("value")),
                "Conditional": "●" if "conditional" in states else "—",
                "Observed": "●" if "observed" in states else "—",
                "Unverified": "●" if "unverified" in states else "—",
                "Runs": len(runs),
            })
    st.dataframe(matrix, use_container_width=True, hide_index=True)
    st.caption("● = supported by recorded assessment state · ? = unknown / not established · — = not asserted. These columns are independent evidence dimensions, not a single severity score.")

    st.markdown("#### Findings that deserve attention")
    attention = []
    for case in cases:
        for item in all_assessments(case):
            states = states_of(item)
            if "unverified" in states or any(r.get("valid_for_negative_evidence") is False for r in run_records(item)):
                attention.append((case, item))
    if attention:
        for case, item in attention:
            st.markdown(f'<div class="panel"><div class="eyebrow">{case_names[case["case_id"]]} · EVIDENCE GAP</div><b>{item.get("capability","Unnamed capability")}</b><p class="finding">{finding_sentence(item)}</p><span class="muted">{flatten_text(item.get("limitations"))}</span></div>', unsafe_allow_html=True)
    else:
        st.markdown('<div class="empty-state">No unresolved evidence gaps were recorded in the current assessments.</div>', unsafe_allow_html=True)

    st.markdown("#### Investigation integrity")
    st.markdown('<div class="notice"><b>Important:</b> An invalid or incomplete run cannot support a negative conclusion. “Not observed” is not the same as “does not happen.” TruthLens keeps these states separate.</div>', unsafe_allow_html=True)

# ---------- Case investigation ----------
elif page == "Case Investigation":
    default_case = st.session_state.get("selected_case", case_ids[0])
    if default_case not in case_by_id:
        default_case = case_ids[0]
    chosen = st.selectbox("Select case file", case_ids, index=case_ids.index(default_case), format_func=lambda x: case_names[x])
    st.session_state["selected_case"] = chosen
    case = case_by_id[chosen]
    items = all_assessments(case)

    st.markdown(f"### {case_names[chosen]}")
    st.caption(f"Case identifier: `{chosen}` · Binary SHA-256: `{case.get('binary_sha256','not recorded')}`")
    tab_summary, tab_paths, tab_runs, tab_ai = st.tabs(["01  Summary", "02  Paths", "03  Runs", "04  AI check"])

    with tab_summary:
        st.markdown("#### Capability findings")
        for idx, item in enumerate(items):
            states = states_of(item)
            with st.container(border=True):
                left, right = st.columns([3, 1])
                with left:
                    st.markdown(f"**{item.get('capability','Unnamed capability')}**")
                    st.markdown("".join(pill(s) for s in states) or '<span class="pill pill-slate">No state recorded</span>', unsafe_allow_html=True)
                    st.caption(f"Function: `{item.get('function') or 'not identified'}`  ·  Address: `{item.get('address') or 'not available'}`")
                with right:
                    st.markdown(f'<div class="eyebrow">Assessment {idx+1}</div><div style="font-size:.82rem;color:#596158">{len(run_records(item))} run record(s)</div>', unsafe_allow_html=True)
                st.markdown(f"**Finding**  \n{finding_sentence(item)}")
                basis = item.get("basis", {})
                if basis:
                    st.markdown("**Why this state was assigned**")
                    for key, value in basis.items():
                        st.markdown(f"- **{key.replace('_',' ').title()}:** {flatten_text(value)}")
                reach = item.get("static_reachability") or {}
                if isinstance(reach, dict):
                    st.markdown(f"**Static reachability:** `{reach.get('value') if reach.get('value') is not None else 'Unknown'}` — {reach.get('basis','No basis recorded')}")
                indicators = as_list(item.get("indicators_found"))
                if indicators:
                    st.markdown("**Static indicators**")
                    for indicator in indicators:
                        st.code(str(indicator), language="text")
                limitations = as_list(item.get("limitations"))
                if limitations:
                    st.markdown("**Limitations**")
                    for limitation in limitations:
                        st.markdown(f"- {flatten_text(limitation)}")

    with tab_paths:
        st.markdown("#### Capability path explorer")
        st.caption("A focused view of the evidence path for each capability. It does not invent call edges when a call graph is unavailable.")
        if not items:
            st.info("No capability assessments are recorded for this case.")
        else:
            cap_options = list(range(len(items)))
            selected_idx = st.selectbox("Choose capability", cap_options, format_func=lambda i: items[i].get("capability", f"Capability {i+1}"), key="path_cap")
            item = items[selected_idx]
            states = states_of(item)
            stages = [
                ("Static indicator", "indicator_only" in states, "Strings / imports / other static clues"),
                ("Function identified", "implemented" in states, item.get("function") or "No implementing function identified"),
                ("Reachability established", "reachable" in states, flatten_text(item.get("static_reachability")) or "No call-graph evidence recorded"),
                ("Condition identified", "conditional" in states, flatten_text(item.get("trigger")) or "No trigger condition established"),
                ("Runtime effect observed", "observed" in states, "A recorded execution produced a relevant effect" if "observed" in states else "No valid observation recorded"),
            ]
            for n, (label, supported, detail) in enumerate(stages):
                mark = "✓" if supported else "?" if label in ["Reachability established", "Condition identified"] and not detail else "—"
                bg = "#edf4ee" if supported else "#f7f6f1"
                st.markdown(f'<div class="path-node" style="background:{bg}"><div style="display:flex;justify-content:space-between;gap:10px"><strong>{n+1:02d} · {label}</strong><span class="mono">{mark}</span></div><div class="finding">{detail}</div></div>', unsafe_allow_html=True)
                if n < len(stages)-1:
                    st.markdown('<div class="path-connector">↓ evidence relationship not assumed</div>', unsafe_allow_html=True)
            if item.get("function") and item.get("address"):
                st.markdown(f'<div class="good-note">Identified function: <code>{item["function"]}</code> at <code>{item["address"]}</code>. Identification alone does not prove reachability or execution.</div>', unsafe_allow_html=True)
            else:
                st.markdown('<div class="notice">No implementing function is identified in this assessment. Static indicators and runtime effects are shown as separate evidence.</div>', unsafe_allow_html=True)

            st.markdown("#### Evidence chain")
            for r in run_records(item):
                valid = r.get("valid_for_negative_evidence")
                badge = "Valid run record" if valid is True else "Excluded from negative evidence" if valid is False else "Validity not specified"
                css = "pill-green" if valid is True else "pill-amber" if valid is False else "pill-slate"
                st.markdown(f'<div class="panel-tight"><span class="evidence-id">{get_run_name(r)}</span><br><span class="pill {css}">{badge}</span><p class="finding">Function ran: <b>{r.get("function_ran") if r.get("function_ran") is not None else "Unknown"}</b> · Effect observed: <b>{r.get("effect_observed") if r.get("effect_observed") is not None else "Unknown"}</b></p><span class="muted">{flatten_text(r.get("problems"))}</span></div>', unsafe_allow_html=True)

    with tab_runs:
        st.markdown("#### Execution runs")
        run_names = sorted({get_run_name(r) for item in items for r in run_records(item)})
        if not run_names:
            st.markdown('<div class="empty-state">No run records are linked to this case.</div>', unsafe_allow_html=True)
        else:
            selected_run = st.selectbox("Inspect run", run_names)
            raw = load_run(chosen, selected_run)
            related = [(item, r) for item in items for r in run_records(item) if get_run_name(r) == selected_run]
            if raw:
                facts = raw.get("facts", raw)
                c1, c2, c3, c4 = st.columns(4)
                c1.metric("Duration", f'{facts.get("duration_seconds", raw.get("duration_seconds","—"))} s' if facts.get("duration_seconds", raw.get("duration_seconds")) is not None else "—")
                c2.metric("Timed out", "Yes" if facts.get("timed_out", raw.get("timed_out")) else "No")
                c3.metric("Function hits", len(facts.get("function_hits", raw.get("function_hits", [])) or []))
                c4.metric("Hook errors", len(facts.get("hook_errors", raw.get("hook_errors", [])) or []))
                stdout = facts.get("stdout", raw.get("stdout", ""))
                if stdout:
                    st.markdown("**Program output**")
                    st.code(str(stdout), language="text")
                for title, key in [("Files opened", "files_opened"), ("Files written", "files_written"), ("API calls", "api_calls"), ("Function hits", "function_hits"), ("Hook errors", "hook_errors"), ("Processes", "processes"), ("Registry activity", "registry"), ("Environment", "env"), ("Network", "network")]:
                    value = facts.get(key, raw.get(key))
                    if value:
                        with st.expander(f"{title} · {len(value) if isinstance(value,list) else 1}"):
                            st.json(value)
                with st.expander("Raw runtime evidence"):
                    st.json({k:v for k,v in raw.items() if not k.startswith("_")})
            else:
                st.warning("The assessment references this run, but its raw JSON file could not be matched automatically.")
            if related:
                st.markdown("**Assessment interpretation**")
                for item, record in related:
                    st.markdown(f'<div class="panel-tight"><b>{item.get("capability","Capability")}</b><p class="finding">Function ran: {record.get("function_ran") if record.get("function_ran") is not None else "Unknown"} · Effect observed: {record.get("effect_observed") if record.get("effect_observed") is not None else "Unknown"} · Valid for negative evidence: {record.get("valid_for_negative_evidence")}</p><span class="muted">{flatten_text(record.get("problems"))}</span></div>', unsafe_allow_html=True)

            if len(run_names) >= 2:
                st.markdown("#### Compare two runs")
                left_run, right_run = st.columns(2)
                with left_run:
                    a = st.selectbox("Baseline run", run_names, index=0, key="diff_a")
                with right_run:
                    b = st.selectbox("Comparison run", run_names, index=1 if len(run_names)>1 else 0, key="diff_b")
                ra, rb = load_run(chosen, a), load_run(chosen, b)
                if ra and rb:
                    def facts_of(x): return x.get("facts", x)
                    fa, fb = facts_of(ra), facts_of(rb)
                    compare_keys = ["stdout", "files_opened", "files_written", "api_calls", "function_hits", "hook_errors", "env", "network"]
                    diff_rows = []
                    for key in compare_keys:
                        va = fa.get(key, ra.get(key))
                        vb = fb.get(key, rb.get(key))
                        if va != vb:
                            diff_rows.append({"Evidence field": key.replace("_"," ").title(), "Baseline": flatten_text(va) or "—", "Comparison": flatten_text(vb) or "—"})
                    if diff_rows:
                        st.dataframe(diff_rows, use_container_width=True, hide_index=True)
                    else:
                        st.success("No differences found in the compared recorded fields.")
                    st.caption("This is a field-level comparison of recorded JSON, not proof that the runs were equivalent in every respect.")

    with tab_ai:
        st.markdown("#### AI claim verification")
        st.caption("AI output is treated as a claim to test against evidence—not as the authority that decides what the binary does.")
        claim_files = list((CLAIMS_DIR / chosen).glob("*.json")) if (CLAIMS_DIR / chosen).exists() else []
        verdict_files = list((VERDICTS_DIR / chosen).glob("*.json")) if (VERDICTS_DIR / chosen).exists() else []
        if not claim_files:
            st.markdown('<div class="empty-state"><div style="font-size:1.1rem;font-weight:800;color:#30362f">No AI claims recorded yet</div><p>TruthLens will show claim-by-claim support only after a model output is saved in the claims folder. No agreement score or accuracy metric is fabricated.</p></div>', unsafe_allow_html=True)
        else:
            for p in claim_files:
                data = read_json(p)
                with st.expander(f"Claim source · {p.name}", expanded=True):
                    st.json(data if data is not None else {"error":"Could not parse JSON"})
            if verdict_files:
                st.markdown("**Evidence-based verdict records**")
                for p in verdict_files:
                    with st.expander(p.name):
                        st.json(read_json(p))
            else:
                st.info("Claims exist, but no verdict JSON has been generated yet. Run the evidence-backed verdict pipeline before presenting a conclusion.")

# ---------- Evidence ledger ----------
elif page == "Evidence Ledger":
    st.markdown("### Evidence ledger")
    st.caption("A traceable index of assessment references and runtime records. Use the filters to move from a capability to its supporting artefacts.")
    rows = evidence_records(cases)
    if not rows:
        st.markdown('<div class="empty-state">No evidence references were found in the assessment JSON files.</div>', unsafe_allow_html=True)
    else:
        f1, f2 = st.columns(2)
        case_filter = f1.selectbox("Case", ["All cases"] + case_ids, format_func=lambda x: "All cases" if x == "All cases" else case_names[x])
        cap_names = sorted({r["capability"] for r in rows})
        cap_filter = f2.selectbox("Capability", ["All capabilities"] + cap_names)
        filtered = [r for r in rows if (case_filter == "All cases" or r["case"] == case_filter) and (cap_filter == "All capabilities" or r["capability"] == cap_filter)]
        st.markdown(f"**{len(filtered)} evidence reference(s)**")
        st.dataframe(filtered, use_container_width=True, hide_index=True)
        st.markdown("#### Open a raw evidence file")
        refs = sorted({r["evidence reference"] for r in filtered})
        for ref in refs:
            path = evidence_path(ref)
            with st.expander(ref):
                if path.exists() and path.is_file():
                    st.caption(f"Resolved file: {path}")
                    st.json(read_json(path) or {"note":"File exists but could not be parsed as JSON."})
                else:
                    st.warning("Referenced artefact is not present at the expected project-relative path.")
    st.markdown("#### Evidence quality key")
    q1, q2, q3 = st.columns(3)
    q1.markdown('<div class="panel-tight"><b>Supports a positive observation</b><p class="finding">A recorded effect can support what happened in that run.</p></div>', unsafe_allow_html=True)
    q2.markdown('<div class="panel-tight"><b>Supports a negative conclusion</b><p class="finding">Only a sufficiently valid run with relevant coverage can support absence.</p></div>', unsafe_allow_html=True)
    q3.markdown('<div class="panel-tight"><b>Does not establish reachability</b><p class="finding">A function address or string alone is not a call graph.</p></div>', unsafe_allow_html=True)

# ---------- New binary intake ----------
elif page == "Analyze a Binary":
    st.markdown("### Analyze a binary")
    st.caption("A safe, staged intake for first-pass static triage. Uploading a file does not execute it.")
    st.markdown('<div class="notice"><b>Execution safety:</b> TruthLens performs static inspection only in this workflow. Do not run unknown binaries on your host. Dynamic analysis belongs in a controlled, isolated lab.</div>', unsafe_allow_html=True)
    uploaded = st.file_uploader("Choose a binary for static triage", type=None, help="Any file can be selected. The checks below are best-effort and format-dependent.")
    if uploaded:
        data = uploaded.getvalue()
        digest = hashlib.sha256(data).hexdigest()
        st.markdown("#### File identity")
        a,b,c = st.columns(3)
        a.metric("Size", f"{len(data):,} bytes")
        b.metric("SHA-256", digest[:16] + "…")
        c.metric("Format hint", "PE" if data[:2] == b"MZ" else "ELF" if data[:4] == b"\x7fELF" else "Unknown")
        st.code(digest, language="text")
        st.markdown("#### Static inspection")
        if data[:2] == b"MZ" and len(data) >= 0x40:
            pe_offset = int.from_bytes(data[0x3c:0x40], "little")
            if pe_offset + 24 <= len(data) and data[pe_offset:pe_offset+4] == b"PE\0\0":
                machine = int.from_bytes(data[pe_offset+4:pe_offset+6], "little")
                sections = int.from_bytes(data[pe_offset+6:pe_offset+8], "little")
                timestamp = int.from_bytes(data[pe_offset+8:pe_offset+12], "little")
                optional_magic = int.from_bytes(data[pe_offset+24:pe_offset+26], "little") if pe_offset+26 <= len(data) else 0
                arch = {0x14c:"x86",0x8664:"x64",0x1c0:"ARM",0xaa64:"ARM64"}.get(machine, hex(machine))
                fmt = {0x10b:"PE32",0x20b:"PE32+"}.get(optional_magic, "Unknown optional header")
                st.dataframe([
                    {"Property":"Architecture","Value":arch},
                    {"Property":"Format","Value":fmt},
                    {"Property":"Sections","Value":sections},
                    {"Property":"COFF timestamp","Value":datetime.fromtimestamp(timestamp).isoformat(sep=" ", timespec="seconds") if timestamp else "0 / not set"},
                    {"Property":"PE header offset","Value":hex(pe_offset)},
                ], use_container_width=True, hide_index=True)
            else:
                st.warning("MZ signature found, but a valid PE header was not located.")
        elif data[:4] == b"\x7fELF":
            bits = {1:"32-bit",2:"64-bit"}.get(data[4] if len(data)>4 else 0,"Unknown")
            endian = {1:"Little-endian",2:"Big-endian"}.get(data[5] if len(data)>5 else 0,"Unknown")
            st.write(f"ELF · {bits} · {endian}")
        else:
            st.info("No supported PE or ELF header detected. Hashing and string extraction are still available.")
        st.markdown("#### Readable strings")
        strings = re.findall(rb"[\x20-\x7e]{5,}", data)
        decoded = [s.decode("ascii", errors="replace") for s in strings]
        st.caption(f"{len(decoded)} printable ASCII strings of 5+ characters extracted.")
        query = st.text_input("Filter strings", placeholder="Search for a function name, path, URL, or keyword")
        shown = [s for s in decoded if query.lower() in s.lower()] if query else decoded
        st.code("\n".join(shown[:250]) if shown else "No matching strings.", language="text")
        if len(shown) > 250:
            st.caption(f"Showing first 250 of {len(shown)} matches.")
        st.download_button("Download extracted strings", "\n".join(decoded), file_name=f"{Path(uploaded.name).stem}_strings.txt", mime="text/plain")
        st.markdown("#### Next stages")
        stages = [
            ("Hash + file identity", "Done", "SHA-256 and file size calculated in memory."),
            ("Format metadata", "Done" if data[:2] == b"MZ" or data[:4] == b"\x7fELF" else "Best effort", "Header parsing depends on file format."),
            ("Readable strings", "Done", "ASCII strings extracted; Unicode and obfuscated content may be missed."),
            ("Imports + symbols", "Not run", "Requires format-aware tooling."),
            ("Disassembly + call relationships", "Not run", "Requires a supported disassembler / analysis backend."),
            ("Controlled dynamic execution", "Not run", "Intentionally not performed by this upload page."),
        ]
        for label, status, detail in stages:
            st.markdown(f'<div class="panel-tight"><b>{label}</b> <span class="pill {"pill-green" if status=="Done" else "pill-slate"}">{status}</span><div class="finding">{detail}</div></div>', unsafe_allow_html=True)

# ---------- Method ----------
elif page == "Method & Limits":
    st.markdown("### Method & limits")
    st.caption("TruthLens uses separate evidence dimensions. They are not interchangeable and should not be compressed into one confidence score.")
    definitions = [
        ("Implemented", "A function or implementation element has been identified in the binary or supporting analysis.", "Does not prove the function is reachable or executes."),
        ("Reachable", "A supported control-flow or call-relationship analysis indicates a path to the capability.", "A symbol/address alone is not reachability evidence."),
        ("Conditional", "Evidence identifies a gate, trigger, or condition controlling the behaviour.", "A behaviour occurring in one run and not another is not enough if the comparison run is invalid."),
        ("Observed", "A runtime effect was recorded during a specific execution.", "Does not prove all paths, all conditions, or every execution will produce the effect."),
        ("Indicator only", "A string, import, or other static clue suggests a capability or intent.", "Does not establish an implementing function or prove the indicated behaviour."),
        ("Unverified", "Available evidence is insufficient to verify the capability's runtime behaviour.", "Does not mean the capability is absent."),
    ]
    for title, definition, limit in definitions:
        with st.container(border=True):
            st.markdown(f"**{title}**")
            st.write(definition)
            st.caption("Limit: " + limit)
    st.markdown("#### Evidence evaluation rules")
    st.markdown("""
- A positive runtime observation can establish that an effect occurred in that run.
- A missing event is meaningful only when the run and relevant instrumentation are valid for negative evidence.
- Hook failures, missing hooks, timeouts, or incomplete coverage must be visible as limitations.
- Static indicators, function identification, reachability, conditions, and runtime effects remain distinct.
- A case may carry multiple states at once; for example, `indicator_only` and `observed` describe different evidence types.
- An unknown value stays unknown. TruthLens does not silently convert missing data into a negative finding.
""")
    st.markdown("#### Current dataset coverage")
    for case in cases:
        st.markdown(f"**{case_names[case['case_id']]}**")
        for item in all_assessments(case):
            st.markdown(f"- {item.get('capability','Capability')}: " + ", ".join(states_of(item)))
    st.markdown('<div class="notice">Scope note: conclusions are bounded by the binaries, runs, instrumentation, and analysis artefacts actually recorded. The current case set is a research dataset, not a universal malware classifier.</div>', unsafe_allow_html=True)
