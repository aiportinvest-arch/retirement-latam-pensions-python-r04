"""Cap. 2 (a) El sellado de la especificación, reescrito con la
biblioteca estándar. La especificación es inventada."""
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
        raise SystemExit(f"especificación sin sellar {h}")
    return h


spec = {"name": "demo", "rules": ["RP", "RV"], "load": 0.05,
        "verdict": "mejor si el intervalo de 95% está sobre 0"}
h1 = register("demo", spec)
h2 = register("demo", dict(reversed(list(spec.items()))))
print("primer hash         ", h1)
print("claves en otro orden", h2, "| líneas", len(registry))
for key, value in (("load", 0.051),
                   ("verdict", spec["verdict"] + ".")):
    changed = {**spec, key: value}
    print(f"solo cambia {key:<8}", spec_hash(changed))
    try:
        require_registered(changed)
    except SystemExit as e:
        print("  se detiene:", e)
print("la original pasa    ", require_registered(spec))
