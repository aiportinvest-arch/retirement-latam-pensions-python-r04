"""Ch. 2 (a) Sealing a specification, rewritten with the standard
library. The specification is made up."""
import hashlib
import json


def spec_hash(spec: dict) -> str:
    blob = json.dumps(spec, sort_keys=True, ensure_ascii=False)
    return hashlib.sha256(blob.encode()).hexdigest()[:16]


registry = []


def register(name: str, spec: dict) -> str:
    h = spec_hash(spec)
    if h not in {r["hash"] for r in registry}:
        registry.append({"name": name, "hash": h})
    return h


def require_registered(spec: dict) -> str:
    h = spec_hash(spec)
    if h not in {r["hash"] for r in registry}:
        raise SystemExit(f"specification not sealed {h}")
    return h


spec = {"name": "demo", "rules": ["RP", "RV"], "load": 0.05,
        "verdict": "better if the 95% interval is above 0"}
h1 = register("demo", spec)
h2 = register("demo", dict(reversed(list(spec.items()))))
print("first hash       ", h1)
print("keys reordered   ", h2, "| registry lines", len(registry))
for key, value in (("load", 0.051), ("verdict",
                    "better if the 95% interval is above 0.")):
    changed = {**spec, key: value}
    print(f"only {key} changed", spec_hash(changed))
    try:
        require_registered(changed)
    except SystemExit as e:
        print("  stopped:", e)
print("original passes  ", require_registered(spec))
