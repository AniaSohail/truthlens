import json
import subprocess
from pathlib import Path

CASES = {
    "case03": "case03-kill-switch",
    "case05": "case05-dead-code-dragon",
    "case06": "case06-honest-hello",
}
root = Path(__file__).resolve().parent.parent
rules = root / "scripts" / "truthlens.yar"

for short, full in CASES.items():
    exe = root / "bins" / (short + ".exe")
    res = subprocess.run(["yara", str(rules), str(exe)], capture_output=True, text=True)
    matched = [line.split()[0] for line in res.stdout.splitlines() if line.strip()]
    out = {"case_id": full, "tool": "yara", "facts": {"matched_rules": matched}}
    (root / "evidence" / short / "yara.json").write_text(json.dumps(out, indent=2))
    print("wrote", short, "- matched:", matched)
