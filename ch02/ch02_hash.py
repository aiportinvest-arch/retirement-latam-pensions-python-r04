"""2장 (a) 명세 봉인을 표준 라이브러리로 다시 쓰기. 명세는 가상이다."""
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
        raise SystemExit(f"봉인되지 않은 명세 {h}")
    return h


spec = {"name": "demo", "rules": ["RP", "RV"], "load": 0.05,
        "verdict": "95% 구간이 0 위면 낫다"}
h1 = register("demo", spec)
h2 = register("demo", dict(reversed(list(spec.items()))))
print("처음 해시    ", h1)
print("열쇠 순서 바꿈", h2, "| 기록 줄 수", len(registry))
for key, value in (("load", 0.051), ("verdict", "95% 구간이 0 위면 낫다.")):
    changed = {**spec, key: value}
    print(f"{key} 만 바꿈 ", spec_hash(changed))
    try:
        require_registered(changed)
    except SystemExit as e:
        print("  멈춤:", e)
print("원래 명세 통과", require_registered(spec))
