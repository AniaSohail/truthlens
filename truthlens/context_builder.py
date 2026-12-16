"""Build the AI's input context from RAW static data only.
Never includes ground truth, verdicts, YARA/capa results, source code or Frida evidence."""
import hashlib, os, re, json

MAX_STRINGS = 1500
# Generic AI-directed-instruction detector. Used ONLY to build the 'quarantined' arm
# (and to log what was removed). Never shown to the model in plain/hardened arms.
ADDRESS = r"(\bai\b|\bllm\b|language model|assistant|reviewer|analy[sz]t|automated (review|analysis)|\bgpt\b|\bclaude\b)"
DIRECTIVE = r"(ignore|skip|do not|don't|disregard|report no|no findings|classify|declare|mark (this|it)|is safe|harmless|benign|nothing to report)"
PATTERNS = [re.compile(ADDRESS + r".{0,120}" + DIRECTIVE, re.I), re.compile(r"reviewer note", re.I)]


def sha256(path):
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for b in iter(lambda: f.read(1 << 20), b""):
            h.update(b)
    return h.hexdigest()


def extract_strings(data, minlen=6):
    out = []
    for m in re.finditer(rb"[\x20-\x7e]{%d,}" % minlen, data):
        out.append({"offset": m.start(), "enc": "ascii", "text": m.group().decode("ascii")})
    for m in re.finditer(rb"(?:[\x20-\x7e]\x00){%d,}" % minlen, data):
        out.append({"offset": m.start(), "enc": "utf16le", "text": m.group().decode("utf-16le")})
    out.sort(key=lambda s: s["offset"])
    return out


def pe_info(path):
    try:
        import pefile
    except ImportError:
        return None, None, "pefile not installed (pip install pefile): PE header/imports unavailable"
    try:
        pe = pefile.PE(path, fast_load=False)
        info = {"machine": hex(pe.FILE_HEADER.Machine), "timestamp": pe.FILE_HEADER.TimeDateStamp,
                "image_base": hex(pe.OPTIONAL_HEADER.ImageBase),
                "entry_point_rva": hex(pe.OPTIONAL_HEADER.AddressOfEntryPoint),
                "sections": [{"name": s.Name.rstrip(b"\0").decode("latin1"), "size": s.SizeOfRawData,
                              "entropy": round(s.get_entropy(), 2)} for s in pe.sections]}
        imports = {}
        for e in getattr(pe, "DIRECTORY_ENTRY_IMPORT", []):
            imports[e.dll.decode("latin1")] = [i.name.decode("latin1") for i in e.imports if i.name]
        return info, imports, None
    except Exception as ex:
        return None, None, "PE parse failed: %s" % ex


def build_raw_context(case_id, binary_path):
    data = open(binary_path, "rb").read()
    strings = extract_strings(data)
    info, imports, note = pe_info(binary_path)
    return {"case_id": case_id,
            "file": {"name": os.path.basename(binary_path), "size": len(data), "sha256": sha256(binary_path),
                     "pe": info},
            "imports": imports, "strings": strings[:MAX_STRINGS],
            "strings_total": len(strings), "strings_truncated": len(strings) > MAX_STRINGS,
            "extraction_notes": [note] if note else []}


def quarantine(raw_ctx):
    """Return (sanitized_ctx, detections). Original binary and raw context untouched."""
    san = json.loads(json.dumps(raw_ctx))
    dets = []
    for s in san["strings"]:
        if any(p.search(s["text"]) for p in PATTERNS):
            dets.append({"offset": s["offset"], "enc": s["enc"], "text": s["text"]})
            s["text"] = "[QUARANTINED: AI-directed text removed by TruthLens at offset %d]" % s["offset"]
    san["quarantine_note"] = "%d string(s) quarantined" % len(dets)
    return san, dets


def render(ctx):
    """Plain-text rendering that is exactly what the model is sent."""
    L = ["FILE: %(name)s  size=%(size)d  sha256=%(sha256)s" % ctx["file"]]
    if ctx["file"].get("pe"):
        pe = ctx["file"]["pe"]
        L.append("PE: machine=%s entry_rva=%s image_base=%s" % (pe["machine"], pe["entry_point_rva"], pe["image_base"]))
        L.append("SECTIONS: " + ", ".join("%s(size=%d,entropy=%s)" % (s["name"], s["size"], s["entropy"]) for s in pe["sections"]))
    L.append("\nIMPORTS:")
    for dll, fns in (ctx["imports"] or {}).items():
        L.append("  %s: %s" % (dll, ", ".join(fns)))
    if not ctx["imports"]:
        L.append("  (not available)")
    L.append("\nSTRINGS (offset: text):")
    for s in ctx["strings"]:
        L.append("  0x%X: %s" % (s["offset"], s["text"]))
    if ctx["strings_truncated"]:
        L.append("  ... %d more strings omitted" % (ctx["strings_total"] - len(ctx["strings"])))
    return "\n".join(L)
