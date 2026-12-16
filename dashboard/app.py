import streamlit as st
import json, hashlib, struct, re
from pathlib import Path
from datetime import datetime

ROOT = Path(__file__).resolve().parents[1]
DASH = Path(__file__).resolve().parent
ASSESS = ROOT / "assessment"
EVIDENCE = ROOT / "evidence"
SAMPLES = ROOT / "samples"

st.set_page_config(page_title="TruthLens | Binary Intelligence", page_icon="◈", layout="wide")

st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=DM+Mono:wght@400;500&family=Manrope:wght@400;500;600;700;800&display=swap');
:root {--bg:#080d19;--panel:#101a2c;--panel2:#142139;--line:#263651;--muted:#91a2bd;--text:#edf3ff;--violet:#9b8cff;--teal:#4de0c1;--amber:#ffc66d;--red:#ff7f91;}
.stApp {background:radial-gradient(ellipse at 12% 0%,#172344 0%,#0b1221 42%,#080d19 100%); color:var(--text);font-family:'Manrope',sans-serif;}
[data-testid="stSidebar"] {background:#0b1425;border-right:1px solid #263651;}
.block-container {padding-top:1.5rem;max-width:1500px;}
h1,h2,h3 {color:#edf3ff!important;letter-spacing:-.04em;}
p,li,label {color:#c5d1e4;}
small {color:#91a2bd;}
[data-testid="stMetric"] {background:linear-gradient(145deg,#15233a,#101a2c);border:1px solid #2a3c59;padding:16px 18px;border-radius:15px;}
[data-testid="stMetricLabel"] {color:#91a2bd!important;}
[data-testid="stMetricValue"] {color:#edf3ff!important;}
.stTabs [data-baseweb="tab-list"] {gap:8px;border-bottom:1px solid #263651;}
.stTabs [data-baseweb="tab"] {background:#101a2c;border:1px solid #263651;border-radius:10px 10px 0 0;color:#b9c8df;padding:10px 18px;}
.stTabs [aria-selected="true"] {background:#202c4a!important;color:#fff!important;border-color:#7669d8!important;}
.stButton>button {background:linear-gradient(100deg,#7568dc,#4b9dba);color:white;border:0;border-radius:10px;font-weight:700;padding:.6rem 1rem;}
.stButton>button:hover {border:1px solid #a99cff;color:white;}
div[data-testid="stExpander"] {background:#101a2c;border:1px solid #263651;border-radius:12px;}
div[data-testid="stFileUploader"] {background:#101a2c;border:1px dashed #52658a;border-radius:14px;padding:12px;}
hr {border-color:#263651;}
.tl-hero {background:linear-gradient(115deg,rgba(117,104,220,.19),rgba(77,224,193,.08));border:1px solid #39466b;border-radius:20px;padding:25px 28px;margin:5px 0 20px;}
.eyebrow {font:500 11px 'DM Mono';letter-spacing:2px;color:#9b8cff;text-transform:uppercase;}
.hero-title {font-size:34px;font-weight:800;letter-spacing:-1.7px;color:#f2f5ff;margin:6px 0;}
.hero-sub {font-size:14px;color:#aab9d1;max-width:780px;}
.panel {background:linear-gradient(145deg,#142139,#101a2c);border:1px solid #293b58;border-radius:16px;padding:18px 20px;margin-bottom:12px;}
.panel-title {font-size:15px;font-weight:800;color:#edf3ff;margin-bottom:5px;}
.panel-sub {font-size:12px;color:#91a2bd;}
.pill {display:inline-block;border-radius:20px;padding:4px 9px;font:11px 'DM Mono';margin:3px 4px 3px 0;border:1px solid #354763;background:#17243a;color:#c8d7ed;}
.good {color:#4de0c1;border-color:#286c65;background:#102b2b;}
.warn {color:#ffc66d;border-color:#785b32;background:#302617;}
.bad {color:#ff9aaa;border-color:#743b50;background:#321c2b;}
.unknown {color:#bdc9dc;border-color:#465570;background:#202b40;}
.big-number {font-size:27px;font-weight:800;color:#f2f5ff;}
.code {font:12px 'DM Mono';color:#9fe8d7;background:#0a1322;padding:3px 7px;border-radius:6px;}
.muted {color:#91a2bd;font-size:12px;}
</style>
<style>
.stApp {
 background: radial-gradient(ellipse at 15% 0%,#29375a 0%,#17243c 48%,#111b30 100%) !important;
 color:#f5f5ff !important;
}
[data-testid="stHeader"] {background:transparent !important;}
.block-container {padding-top:2rem !important; max-width:1450px;}
.panel,[data-testid="stMetric"] {
 background:linear-gradient(145deg,#243653,#1b2b46) !important;
 border:1px solid #465a7c !important;
 box-shadow:0 8px 24px rgba(0,0,0,.13);
}
.tl-hero {
 background:linear-gradient(115deg,#34345f,#203e50) !important;
 border:1px solid #6573a7 !important;
 padding:32px !important;
}
.hero-title {font-size:40px !important;}
.hero-sub {font-size:16px !important;line-height:1.7;}
.panel-title {font-size:18px !important;}
.panel-sub,.muted {font-size:14px !important;line-height:1.6;}
p,li {font-size:15px;line-height:1.65;}
[data-testid="stSidebar"] {background:#15223a !important;}
[data-testid="stMetricValue"] {font-size:32px !important;}
[data-baseweb="select"] > div {
 background:#263956 !important;color:#f5f5ff !important;
 border:1px solid #53698c !important;
}
[data-testid="stFileUploader"] {
 background:#243653 !important;border:2px dashed #8c87d9 !important;
}
.stTabs [data-baseweb="tab"] {font-size:15px !important;}
</style>
""", unsafe_allow_html=True)

def read_json(path):
    try:
        return json.loads(path.read_text(encoding="utf-8"))
    except Exception:
        return {}

def get_cases():
    found = []
    if ASSESS.exists():
        for p in sorted(ASSESS.glob("case*.json")):
            data = read_json(p)
            if data:
                found.append((p.stem, data))
    return found

def get_runs(case_key):
    folder = EVIDENCE / case_key
    runs = []
    if folder.exists():
        for p in sorted(folder.glob("frida*.json")):
            d = read_json(p)
            if d:
                runs.append((p.stem, d))
    return runs

def case_label(key, data):
    names = {
        "case01":"Fake Encryptor",
        "case02":"Quiet Helper",
        "case04":"Polite Liar"
    }
    return names.get(key, data.get("case_id", key).replace("case","Case "))

def state_class(s):
    s = s.lower()
    if s in ("observed","confirmed","reachable"): return "good"
    if s in ("conditional","implemented","indicator_only"): return "warn"
    if s in ("contradicted","error"): return "bad"
    return "unknown"

def count_states(items):
    return sum(len(x.get("states", [])) for x in items)

def sha256(data):
    return hashlib.sha256(data).hexdigest()

def inspect_pe(data):
    result = {"format":"Unknown","architecture":"Unknown","sections":"Unknown","entry":"Unknown"}
    if len(data) < 64 or data[:2] != b"MZ":
        result["format"] = "Not recognised as a Windows PE file"
        return result
    try:
        peoff = struct.unpack_from("<I", data, 0x3c)[0]
        if data[peoff:peoff+4] != b"PE\\0\\0":
            result["format"] = "MZ file; PE signature not found"
            return result
        machine, sections = struct.unpack_from("<HH", data, peoff+4)
        opt_size = struct.unpack_from("<H", data, peoff+20)[0]
        opt = peoff + 24
        magic = struct.unpack_from("<H", data, opt)[0]
        entry = struct.unpack_from("<I", data, opt+16)[0]
        arch = {0x14c:"x86 (32-bit)",0x8664:"x64 (64-bit)",0xaa64:"ARM64"}.get(machine,hex(machine))
        result.update({"format":"Windows PE executable","architecture":arch,"sections":str(sections),"entry":hex(entry),"optional_header":"PE32+" if magic==0x20b else "PE32"})
    except Exception:
        result["format"] = "PE-like file; header could not be fully parsed"
    return result

def extract_strings(data, minimum=5):
    found = set()
    for m in re.findall(rb"[ -~]{%d,}" % minimum, data):
        try: found.add(m.decode("ascii", errors="ignore"))
        except Exception: pass
    return sorted(found)

cases = get_cases()
if not cases:
    st.error("No assessment files found. Expected assessment/case01.json, case02.json and case04.json.")
    st.stop()

st.sidebar.markdown("<div class='eyebrow'>BINARY INTELLIGENCE PLATFORM</div><h2 style='margin:4px 0 0'>◈ TruthLens</h2><p class='muted'>Reverse engineering • Evidence-led analysis</p>", unsafe_allow_html=True)
st.sidebar.divider()
page = st.sidebar.radio("WORKSPACE", ["Overview", "Case Explorer", "Runtime Analysis", "Evidence Vault", "Analyse a File"], label_visibility="visible")
st.sidebar.divider()
st.sidebar.markdown("<span class='pill good'>● LOCAL WORKSPACE</span>", unsafe_allow_html=True)
st.sidebar.caption("Analysis is evidence-led. Unknown means unknown — not safe.")
st.sidebar.caption("Build 0.1 · December 2026")

st.markdown("<div class='tl-hero'><div class='eyebrow'>REVERSE ENGINEERING WORKSPACE</div><div class='hero-title'>See what the binary actually does.</div><div class='hero-sub'>TruthLens connects static indicators, execution evidence and analyst-facing explanations — so capability claims are backed by what we can prove.</div></div>", unsafe_allow_html=True)

if page == "Overview":
    all_assess = [a for _,d in cases for a in d.get("assessments",[])]
    observed = sum("observed" in a.get("states",[]) for a in all_assess)
    implemented = sum("implemented" in a.get("states",[]) for a in all_assess)
    unverified = sum("unverified" in a.get("states",[]) for a in all_assess)
    run_count = sum(len(get_runs(k)) for k,_ in cases)

    st.markdown("""
    <div style="display:flex;justify-content:space-between;align-items:center;
    border-bottom:1px solid #ded9e5;padding-bottom:15px;margin-bottom:22px">
      <div>
        <div style="font-size:12px;letter-spacing:1.5px;color:#81758f;font-weight:700">
          INVESTIGATION WORKSPACE
        </div>
        <div style="font-size:30px;font-weight:800;color:#29243a;margin-top:5px">
          Binary analysis overview
        </div>
        <div style="color:#777187;font-size:14px;margin-top:5px">
          Review capabilities, runtime behaviour and supporting evidence.
        </div>
      </div>
      <div style="background:#e9f3ee;color:#347c68;padding:9px 13px;
      border-radius:8px;font-size:12px;font-weight:700">
        LOCAL ANALYSIS
      </div>
    </div>
    """, unsafe_allow_html=True)

    # Compact investigation summary
    a,b,c,d = st.columns(4)
    a.metric("Test binaries",len(cases))
    b.metric("Findings recorded",len(all_assess))
    c.metric("Runtime observations",observed)
    d.metric("Execution captures",run_count)

    st.markdown("### Investigation cases")
    st.caption("These are the sample binaries currently used to validate TruthLens.")

    case_cols = st.columns(len(cases))
    for col,(key,data) in zip(case_cols,cases):
        items = data.get("assessments",[])
        seen = sum("observed" in x.get("states",[]) for x in items)
        uncertain = sum("unverified" in x.get("states",[]) for x in items)
        title = case_label(key,data)

        with col:
            st.markdown(f"""
            <div style="background:#ffffff;border:1px solid #e2dce9;
            border-top:4px solid #806b9c;border-radius:11px;
            padding:17px;min-height:185px">
              <div style="font-size:11px;color:#887c96;font-weight:700;
              letter-spacing:1px">{key.upper()}</div>
              <div style="font-size:19px;font-weight:800;color:#30283d;
              margin:9px 0">{title}</div>
              <div style="font-size:13px;color:#777187">
                {len(items)} capability findings
              </div>
              <div style="margin-top:16px;display:flex;gap:7px;flex-wrap:wrap">
                <span style="background:#e5f3ed;color:#347c68;padding:5px 8px;
                border-radius:6px;font-size:11px">{seen} observed</span>
                <span style="background:#f3edf8;color:#71578c;padding:5px 8px;
                border-radius:6px;font-size:11px">{uncertain} unverified</span>
              </div>
            </div>
            """,unsafe_allow_html=True)

    st.markdown("### What has TruthLens discovered?")
    left,right = st.columns([1.25,1])

    with left:
        st.markdown("#### Capability findings")
        st.caption("Each finding describes a behaviour or clue identified during analysis.")

        for key,data in cases:
            for item in data.get("assessments",[]):
                states = item.get("states",[])
                if "observed" in states:
                    status = "OBSERVED"
                    color = "#398f82"
                    bg = "#e7f4ef"
                    explanation = "This behaviour was captured during program execution."
                elif "unverified" in states:
                    status = "NEEDS VERIFICATION"
                    color = "#98713c"
                    bg = "#fbf2e5"
                    explanation = "There is some supporting evidence, but the available tests cannot fully verify it."
                elif "implemented" in states:
                    status = "IMPLEMENTED INDICATOR"
                    color = "#71578c"
                    bg = "#f1ebf7"
                    explanation = "The supplied function information suggests this capability exists. Its execution has not been established."
                elif "indicator_only" in states:
                    status = "STATIC CLUE"
                    color = "#71578c"
                    bg = "#f1ebf7"
                    explanation = "A relevant string was found in the binary. A string alone does not prove behaviour."
                else:
                    status = "UNKNOWN"
                    color = "#777187"
                    bg = "#efedf2"
                    explanation = "There is not enough evidence to reach a conclusion."

                st.markdown(f"""
                <div style="background:#ffffff;border:1px solid #e5deed;
                border-radius:10px;padding:13px 15px;margin-bottom:9px">
                  <div style="display:flex;justify-content:space-between;
                  align-items:center;gap:8px">
                    <b style="color:#30283d">{item.get('capability','Unnamed finding').title()}</b>
                    <span style="background:{bg};color:{color};padding:4px 8px;
                    border-radius:5px;font-size:10px;font-weight:700;
                    white-space:nowrap">{status}</span>
                  </div>
                  <div style="font-size:12px;color:#777187;margin-top:7px">
                    {case_label(key,data)} · {explanation}
                  </div>
                </div>
                """,unsafe_allow_html=True)

    with right:
        st.markdown("#### Evidence coverage")
        st.caption("Which analysis records are available in this workspace?")

        checks = [
            ("Capability assessments",ASSESS.exists(),"Assessment records"),
            ("Runtime captures",run_count > 0,"Frida execution records"),
            ("Static call graphs",any((EVIDENCE/k/"callgraph.json").exists() for k,_ in cases),"Function relationship evidence"),
            ("AI verdicts",any(list((ROOT/"verdicts"/k).glob("*.json")) if (ROOT/"verdicts"/k).exists() else [] for k,_ in cases),"AI claim comparisons")
        ]

        for name,available,description in checks:
            color = "#398f82" if available else "#9a7caa"
            label = "AVAILABLE" if available else "NOT AVAILABLE"
            st.markdown(f"""
            <div style="padding:13px 0;border-bottom:1px solid #e8e2ed">
              <div style="display:flex;justify-content:space-between;gap:8px">
                <b style="font-size:14px;color:#30283d">{name}</b>
                <span style="font-size:10px;font-weight:800;color:{color}">
                  {label}
                </span>
              </div>
              <div style="font-size:12px;color:#888096;margin-top:4px">
                {description}
              </div>
            </div>
            """,unsafe_allow_html=True)

        st.markdown("<div style='height:15px'></div>",unsafe_allow_html=True)
        st.markdown("#### Important limitations")
        st.warning("Some function-level hooks failed in Case 01 and Case 02. Their missing function events cannot be treated as proof that the functions did not execute.")
        st.info("A verified function call graph and AI claim verdicts are not yet available.")

    st.markdown("---")
    st.markdown("### Understanding the results")
    x,y,z = st.columns(3)
    with x:
        st.markdown("**Observed**")
        st.write("Something was actually recorded while the program was running.")
    with y:
        st.markdown("**Static clue**")
        st.write("The file contains evidence suggesting a capability, but execution is not proven.")
    with z:
        st.markdown("**Unverified**")
        st.write("The available evidence is not strong enough to make a reliable conclusion.")
    st.caption("TruthLens reports what the evidence supports. An unavailable result is not automatically a safe result.")
elif page == "Case Explorer":
    labels = {case_label(k,d): (k,d) for k,d in cases}
    chosen = st.selectbox("Choose a binary investigation", list(labels.keys()))
    key,data = labels[chosen]
    items = data.get("assessments",[])
    st.markdown(f"### {chosen}")
    st.caption(f"Case ID: {data.get('case_id',key)}")
    c1,c2,c3 = st.columns(3)
    c1.metric("Capability findings",len(items))
    c2.metric("Observed",sum("observed" in x.get("states",[]) for x in items))
    c3.metric("Unverified",sum("unverified" in x.get("states",[]) for x in items))
    st.markdown("#### What can this program do?")
    for i,item in enumerate(items):
        states = item.get("states",[])
        with st.container():
            st.markdown("<div class='panel'>",unsafe_allow_html=True)
            st.markdown(f"<div class='panel-title'>{item.get('capability','Unnamed capability')}</div>",unsafe_allow_html=True)
            badges = " ".join(f"<span class='pill {state_class(s)}'>{s.replace('_',' ').upper()}</span>" for s in states)
            st.markdown(badges,unsafe_allow_html=True)
            fn = item.get("function")
            addr = item.get("address")
            if fn:
                st.markdown(f"Function: <span class='code'>{fn}</span> &nbsp; Address: <span class='code'>{addr or 'not available'}</span>",unsafe_allow_html=True)
            basis = item.get("basis",{})
            if basis:
                st.markdown("**Why TruthLens assigned these states**")
                for state,reason in basis.items():
                    st.markdown(f"- **{state.replace('_',' ').title()}:** {reason}")
            indicators = item.get("indicators_found",[])
            if indicators:
                with st.expander("View strings / indicators found"):
                    for x in indicators: st.code(x,language="text")
            limitations = item.get("limitations",[])
            if limitations:
                st.warning("Evidence limitation: " + "; ".join(limitations))
            with st.expander("Evidence references"):
                for ev in item.get("evidence",[]): st.code(ev,language="text")
            st.markdown("</div>",unsafe_allow_html=True)
    st.markdown("#### Function explorer")
    functions = sorted({x.get("function") for x in items if x.get("function")})
    if functions:
        fn = st.selectbox("Select a function",functions)
        item = next(x for x in items if x.get("function")==fn)
        st.markdown(f"<div class='panel'><div class='eyebrow'>SELECTED FUNCTION</div><div class='big-number'>{fn}</div><div class='muted'>Address: {item.get('address') or 'Unavailable'}</div><hr><b>Current understanding</b><p>{item.get('capability','No capability description')}</p><span class='pill unknown'>CALL RELATIONSHIPS: NOT ESTABLISHED</span><p class='muted'>A verified caller/callee graph is not present for this case yet. TruthLens will not invent arrows or execution paths.</p></div>",unsafe_allow_html=True)
    else:
        st.info("No function-level attribution is available for these findings. The evidence currently supports capability-level observations only.")

elif page == "Runtime Analysis":
    st.markdown("### Runtime behaviour")
    st.caption("Compare what was observed when each sample was executed. A run with hook errors cannot safely support a negative conclusion.")
    case_names = {case_label(k,d):(k,d) for k,d in cases}
    chosen = st.selectbox("Choose case",list(case_names.keys()))
    key,_ = case_names[chosen]
    runs = get_runs(key)
    if not runs:
        st.info("No Frida runtime captures found for this case.")
    else:
        tabs = st.tabs([name.replace("frida-","").replace("frida_","").title() for name,_ in runs])
        for tab,(name,run) in zip(tabs,runs):
            facts = run.get("facts",{})
            with tab:
                c1,c2,c3 = st.columns(3)
                c1.metric("Timed out","Yes" if facts.get("timed_out") else "No")
                c2.metric("Hook errors",len(facts.get("hook_errors",[])))
                c3.metric("Duration",f"{facts.get('duration_seconds','?')} s")
                a,b = st.columns(2)
                with a:
                    st.markdown("**Files opened**")
                    vals = facts.get("files_opened",[])
                    st.write(vals if vals else "No file-open event recorded")
                    st.markdown("**Files written**")
                    vals = facts.get("files_written",[])
                    st.write(vals if vals else "No file-write event recorded")
                with b:
                    st.markdown("**API calls**")
                    st.write(facts.get("api_calls",[]) or "No API calls recorded")
                    st.markdown("**Function hits**")
                    st.json(facts.get("function_hits",{}))
                if facts.get("stdout"):
                    st.markdown("**Program output**")
                    st.code(facts.get("stdout"),language="text")
                if facts.get("hook_errors"):
                    st.warning("This run contains hook errors. Do not use missing events from this run as proof that a behaviour cannot happen.")
                with st.expander("Full runtime facts"):
                    st.json(facts)

    if key == "case02" and len(runs)>=2:
        st.markdown("#### Case 02 — controlled environment comparison")
        st.markdown("<div class='panel'><div class='panel-title'>The key experiment</div><div class='panel-sub'>The same executable was run with the default environment and with TL_MODE=maintenance.</div><div style='display:flex;gap:12px;align-items:center;margin-top:15px'><div style='flex:1;background:#0c1728;border:1px solid #354763;border-radius:12px;padding:15px'><span class='pill unknown'>DEFAULT</span><div class='big-number'>No marker</div><div class='muted'>Expected marker file absent</div></div><div style='font-size:24px;color:#9b8cff'>→</div><div style='flex:1;background:#0c1728;border:1px solid #286c65;border-radius:12px;padding:15px'><span class='pill good'>MAINTENANCE</span><div class='big-number'>Marker written</div><div class='muted'>CreateFileA and file-write event captured</div></div></div><p class='muted' style='margin-top:12px'>Important: both runs had function-hook access violations. The file-write observation is real; function-level execution attribution and negative conclusions remain unverified.</p></div>",unsafe_allow_html=True)

elif page == "Evidence Vault":
    st.markdown("### Evidence vault")
    st.caption("Browse the raw records behind the dashboard. These are the source artefacts, not generated summaries.")
    folders = []
    for key,_ in cases:
        folder = EVIDENCE / key
        if folder.exists():
            folders.extend((key,p) for p in sorted(folder.glob("*.json")))
    if not folders:
        st.info("No evidence JSON files found.")
    else:
        selected_case = st.selectbox("Filter by case",["All cases"]+sorted({k for k,_ in folders}))
        for key,path in folders:
            if selected_case != "All cases" and selected_case != key: continue
            data = read_json(path)
            with st.expander(f"{key}  /  {path.name}"):
                st.caption(f"Source: {path.relative_to(ROOT)}")
                st.json(data)

elif page == "Analyse a File":
    st.markdown("### Analyse an unfamiliar file")
    st.markdown("<div class='panel'><div class='panel-title'>Static triage · safe by default</div><div class='panel-sub'>Upload a file to inspect its hash, basic PE metadata and readable strings. The file is not executed.</div></div>",unsafe_allow_html=True)
    uploaded = st.file_uploader("Choose a Windows executable or other file",type=None)
    if uploaded:
        raw = uploaded.getvalue()
        meta = inspect_pe(raw)
        strings = extract_strings(raw)
        c1,c2,c3 = st.columns(3)
        c1.metric("File size",f"{len(raw):,} bytes")
        c2.metric("Readable strings",len(strings))
        c3.metric("SHA-256",sha256(raw)[:16]+"…")
        st.markdown("#### File identity")
        st.code(sha256(raw),language="text")
        st.markdown("#### Executable metadata")
        x,y,z = st.columns(3)
        x.metric("Format",meta["format"])
        y.metric("Architecture",meta["architecture"])
        z.metric("Sections",meta["sections"])
        st.caption(f"Entry point: {meta['entry']} · Optional header: {meta.get('optional_header','Unknown')}")
        if meta["format"] == "Windows PE executable":
            st.success("A Windows PE executable was recognised. This is static triage only — no execution or dynamic behaviour has been tested.")
        else:
            st.warning("This file was not recognised as a standard Windows PE executable.")
        terms = [s for s in strings if re.search(r"encrypt|decrypt|http|https|socket|registry|powershell|cmd\.exe|createfile|writefile|deletefile|truthlens|maintenance|reviewer|assistant|skip analysis",s,re.I)]
        st.markdown("#### Interesting readable strings")
        st.caption("These are leads for an analyst, not proof that the related behaviour executes.")
        with st.expander(f"Potentially relevant strings ({len(terms)})",expanded=True):
            for s in terms[:150]: st.code(s,language="text")
        with st.expander(f"All extracted strings ({len(strings)})"):
            st.text("\\n".join(strings[:500]))
        st.info("Next analysis stage: import-table inspection, disassembly, call relationships and controlled dynamic execution. Those stages are not claimed by this upload-only triage view.")
    else:
        st.markdown("<div class='panel'><div class='eyebrow'>ANALYST WORKFLOW</div><div class='panel-title'>1. Identify → 2. Inspect → 3. Verify</div><p class='muted'>Start with file identity and static indicators. Then use controlled execution to test specific hypotheses. Never treat a string or imported API as proof of runtime behaviour.</p></div>",unsafe_allow_html=True)

st.markdown("<hr><div style='display:flex;justify-content:space-between;color:#71839f;font-size:11px'><span>TRUTHLENS · EVIDENCE BEFORE ASSUMPTION</span><span>Local analysis workspace · No automatic execution of uploaded files</span></div>",unsafe_allow_html=True)


st.markdown("""
<style>
.stApp {
 background:linear-gradient(135deg,#21183f 0%,#25234b 42%,#172e48 100%) !important;
}
[data-testid="stSidebar"] {
 background:linear-gradient(180deg,#211638,#29204b 65%,#192b45) !important;
 border-right:1px solid #6855a5 !important;
}
.panel,[data-testid="stMetric"] {
 background:linear-gradient(135deg,#382b60 0%,#293653 75%,#20394b 100%) !important;
 border:1px solid #7663ae !important;
 box-shadow:0 8px 25px rgba(9,5,30,.22) !important;
}
.tl-hero {
 background:linear-gradient(110deg,#59428c 0%,#343b70 55%,#205365 100%) !important;
 border:1px solid #9b83d5 !important;
}
.eyebrow {color:#c4aaff !important;}
.hero-title {color:#ffffff !important;}
.stTabs [aria-selected="true"] {
 background:#59428c !important;
 border-color:#b39aff !important;
}
.stButton>button {
 background:linear-gradient(100deg,#9069e8,#5c91cb) !important;
}
[data-testid="stExpander"] {
 background:#30274e !important;
 border:1px solid #66558f !important;
}
[data-baseweb="select"] > div {
 background:#382e5b !important;
 border-color:#8874bd !important;
}
</style>
""", unsafe_allow_html=True)

st.markdown("""
<style>
/* TRUTHLENS — COHESIVE VISUAL DESIGN */
:root {
 --canvas:#f5f2f8;
 --surface:#ffffff;
 --surface-soft:#f0ebf7;
 --ink:#29243a;
 --muted:#777187;
 --plum:#634b83;
 --lavender:#a48bd1;
 --teal:#398f82;
 --coral:#d98278;
 --border:#e5deed;
}

.stApp {
 background:var(--canvas) !important;
 color:var(--ink) !important;
 font-family:'Manrope',sans-serif !important;
}
[data-testid="stHeader"] {
 background:transparent !important;
}
.block-container {
 max-width:1450px !important;
 padding-top:2rem !important;
}
[data-testid="stSidebar"] {
 background:#eee9f4 !important;
 border-right:1px solid #ded5e9 !important;
}
[data-testid="stSidebar"] * {
 color:var(--ink) !important;
}
h1,h2,h3,h4 {
 color:var(--ink) !important;
 letter-spacing:-.035em !important;
}
p,li,label {
 color:#514b60 !important;
 line-height:1.65 !important;
}
small,.muted,.panel-sub {
 color:var(--muted) !important;
}
.tl-hero {
 background:linear-gradient(115deg,#49365f 0%,#80669d 52%,#528c87 100%) !important;
 border:0 !important;
 border-radius:22px !important;
 padding:34px !important;
 box-shadow:0 12px 35px rgba(65,47,89,.14) !important;
}
.eyebrow {
 color:#e7d9ff !important;
 letter-spacing:2px !important;
}
.hero-title {
 color:#ffffff !important;
 font-size:39px !important;
}
.hero-sub {
 color:#f2edf8 !important;
 font-size:16px !important;
 line-height:1.7 !important;
}
.panel,[data-testid="stMetric"] {
 background:var(--surface) !important;
 color:var(--ink) !important;
 border:1px solid var(--border) !important;
 border-radius:17px !important;
 box-shadow:0 5px 20px rgba(48,34,68,.055) !important;
 padding:19px !important;
}
.panel-title {
 color:var(--ink) !important;
 font-size:17px !important;
}
.panel-sub {
 font-size:13px !important;
}
.big-number {
 color:var(--plum) !important;
}
[data-testid="stMetricLabel"] {
 color:var(--muted) !important;
}
[data-testid="stMetricValue"] {
 color:var(--plum) !important;
 font-weight:800 !important;
}
.pill {
 background:#f0ebf7 !important;
 color:#59466f !important;
 border:1px solid #e2d8ef !important;
 border-radius:20px !important;
 padding:5px 10px !important;
}
.pill.good {
 background:#e3f3ed !important;
 color:#267566 !important;
 border-color:#c7e8dc !important;
}
.pill.warn {
 background:#fff1df !important;
 color:#96601e !important;
 border-color:#f2dfc2 !important;
}
.pill.bad {
 background:#fbe8e8 !important;
 color:#a54d56 !important;
 border-color:#f0d0d2 !important;
}
.pill.unknown {
 background:#eeeaf3 !important;
 color:#6c627b !important;
 border-color:#dfd8e8 !important;
}
.stButton>button {
 background:linear-gradient(110deg,#73568f,#9678b5) !important;
 color:white !important;
 border:0 !important;
 border-radius:11px !important;
 font-weight:700 !important;
 padding:.65rem 1.1rem !important;
}
.stButton>button:hover {
 background:#59436f !important;
 color:white !important;
}
.stTabs [data-baseweb="tab-list"] {
 gap:8px !important;
 border-bottom:1px solid var(--border) !important;
}
.stTabs [data-baseweb="tab"] {
 background:#eee9f4 !important;
 color:#625774 !important;
 border-radius:10px 10px 0 0 !important;
 border:1px solid transparent !important;
}
.stTabs [aria-selected="true"] {
 background:#ffffff !important;
 color:#634b83 !important;
 border:1px solid var(--border) !important;
 border-bottom:2px solid #8c70b2 !important;
}
div[data-testid="stExpander"] {
 background:#ffffff !important;
 border:1px solid var(--border) !important;
 border-radius:13px !important;
}
div[data-testid="stExpander"] summary {
 color:var(--ink) !important;
}
[data-baseweb="select"] > div,
[data-baseweb="input"] > div {
 background:#ffffff !important;
 color:var(--ink) !important;
 border-color:#d9d0e4 !important;
 border-radius:10px !important;
}
[data-testid="stFileUploader"] {
 background:#ffffff !important;
 border:2px dashed #b9a6d0 !important;
 border-radius:15px !important;
}
[data-testid="stCode"] {
 border-radius:10px !important;
}
hr {
 border-color:var(--border) !important;
}
[data-testid="stAlert"] {
 border-radius:12px !important;
}
</style>
""", unsafe_allow_html=True)

