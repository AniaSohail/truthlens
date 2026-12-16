import json
from pathlib import Path

CASES = {
    "case03": "case03-kill-switch",
    "case05": "case05-dead-code-dragon",
    "case06": "case06-honest-hello",
}
root = Path(__file__).resolve().parent.parent

for short, full in CASES.items():
    raw = root / "evidence" / short / "capa_raw.json"
    if not raw.exists():
        print("missing:", raw)
        continue
    data = json.loads(raw.read_text())
    rules = data.get("rules", {})
    capabilities = sorted(rules.keys())
    attack = set()
    for rule in rules.values():
        for a in rule.get("meta", {}).get("attack", []) or []:
            attack.add(f'{a.get("tactic", "")}::{a.get("technique", "")} [{a.get("id", "")}]')
    out = {
        "case_id": full,
        "tool": "capa",
        "facts": {"capabilities": capabilities, "attack": sorted(attack)},
    }
    (root / "evidence" / short / "capa.json").write_text(json.dumps(out, indent=2))
    print("wrote", short, "-", len(capabilities), "capabilities")
