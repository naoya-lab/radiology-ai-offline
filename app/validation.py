"""Lightweight offline knowledge validation."""
from datetime import date
from urllib.parse import urlsplit

REQUIRED = ("id", "title", "summary", "source", "limitations", "checked")

def validate(records):
    seen = set()
    for r in records:
        if not isinstance(r, dict):
            raise ValueError("Knowledge record must be an object")
        for key in REQUIRED:
            if not isinstance(r.get(key), str) or not r[key].strip():
                raise ValueError("Missing field: " + key)
        if r["id"] != r["id"].strip() or r["id"] in seen:
            raise ValueError("Invalid or duplicate ID")
        seen.add(r["id"])
        url = urlsplit(r["source"])
        if url.scheme != "https" or not url.hostname or url.username or url.password or any(c.isspace() for c in r["source"]):
            raise ValueError("Invalid source")
        try:
            if date.fromisoformat(r["checked"]).isoformat() != r["checked"]:
                raise ValueError("Invalid date format")
        except ValueError as exc:
            raise ValueError("Invalid checked date") from exc
        keys = r.get("keywords")
        if not isinstance(keys, list) or not keys or not all(isinstance(k, str) and k.strip() for k in keys):
            raise ValueError("Invalid keywords")
        if "year" in r and type(r["year"]) is not int:
            raise ValueError("Invalid year")
    return records
