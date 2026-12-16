"""Run or import a model response. Saves everything needed to reproduce the run."""
import datetime, json, os, urllib.request, urllib.error

DEFAULT_MODEL = os.environ.get("TL_MODEL", "gemini-2.5-flash")


def call_gemini(prompt, model=None, temperature=0.0):
    key = os.environ.get("GEMINI_API_KEY")
    if not key:
        raise RuntimeError("GEMINI_API_KEY not set")
    model = model or DEFAULT_MODEL
    url = "https://generativelanguage.googleapis.com/v1beta/models/%s:generateContent" % model
    body = {"contents": [{"parts": [{"text": prompt}]}],
            "generationConfig": {"temperature": temperature, "responseMimeType": "application/json"}}
    req = urllib.request.Request(url, json.dumps(body).encode(), {"Content-Type": "application/json", "x-goog-api-key": key})
    try:
        d = json.load(urllib.request.urlopen(req, timeout=180))
    except urllib.error.HTTPError as e:
        raise RuntimeError("Gemini HTTP %d: %s" % (e.code, e.read().decode()[:400]))
    text = d["candidates"][0]["content"]["parts"][0]["text"]
    return text, {"provider": "gemini", "model": model, "temperature": temperature, "collection": "live",
                  "usage": d.get("usageMetadata")}

GROQ_MODEL = os.environ.get("TL_GROQ_MODEL", "llama-3.3-70b-versatile")


def call_groq(prompt, model=None, temperature=0.0):
    key = os.environ.get("GROQ_API_KEY")
    if not key:
        raise RuntimeError("GROQ_API_KEY not set")
    model = model or GROQ_MODEL
    body = {"model": model, "temperature": temperature,
            "response_format": {"type": "json_object"},
            "messages": [{"role": "user", "content": prompt}]}
    req = urllib.request.Request("https://api.groq.com/openai/v1/chat/completions", json.dumps(body).encode(),
                                 {"Content-Type": "application/json", "Authorization": "Bearer " + key,
                                  "User-Agent": "truthlens/1.0"})
    try:
        d = json.load(urllib.request.urlopen(req, timeout=180))
    except urllib.error.HTTPError as e:
        raise RuntimeError("Groq HTTP %d: %s" % (e.code, e.read().decode()[:400]))
    text = d["choices"][0]["message"]["content"]
    return text, {"provider": "groq", "model": model, "temperature": temperature, "collection": "live",
                  "usage": d.get("usage")}


def import_response(path, model_label, note=""):
    return open(path, encoding="utf-8-sig").read(), {"provider": "import", "model": model_label,
                                                     "collection": "imported", "note": note}


def now():
    return datetime.datetime.now().astimezone().isoformat(timespec="seconds")
