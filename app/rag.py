"""Small offline Japanese lexical retrieval baseline (not embeddings)."""
import json
import re
import unicodedata
from pathlib import Path

def normalize(value):
    return unicodedata.normalize("NFKC", value).casefold()

def load(path=None):
    paths = [Path(path)] if path else sorted((Path(__file__).resolve().parent.parent / "knowledge").rglob("*.json"))
    if not paths:
        raise ValueError("No knowledge files")
    records = []
    for source in paths:
        batch = json.loads(source.read_text(encoding="utf-8"))
        if not isinstance(batch, list):
            raise ValueError("Expected knowledge list")
        records.extend(batch)
    seen = set()
    for r in records:
        for key in ("id", "title", "summary", "source", "limitations", "checked"):
            if not isinstance(r.get(key), str) or not r[key].strip():
                raise ValueError("Missing field: " + key)
        if r["id"] in seen or not r["source"].startswith("https://"):
            raise ValueError("Invalid ID or source")
        seen.add(r["id"])
        if not isinstance(r.get("keywords"), list) or not all(isinstance(k, str) and k.strip() for k in r["keywords"]):
            raise ValueError("Invalid keywords")
    return records

def search(question, records, limit=3):
    q = normalize(question)
    ranked = []
    for r in records:
        score = 0
        for k in set(map(normalize, r["keywords"])):
            if re.fullmatch(r"[a-z0-9]+", k):
                matched = re.search(r"(?<![a-z0-9])" + re.escape(k) + r"(?![a-z0-9])", q)
            else:
                matched = k in q
            if matched:
                score += len(k)
        if score:
            ranked.append((score, r))
    ranked.sort(key=lambda x: (-x[0], x[1]["id"]))
    return [r for _, r in ranked[:max(0, limit)]]

def context(records):
    return json.dumps([{k:r[k] for k in ("id","title","summary","source","limitations")} for r in records], ensure_ascii=False)
