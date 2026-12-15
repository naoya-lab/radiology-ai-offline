"""Offline-first prototype. No third-party Python dependencies."""
import argparse
import json
import sqlite3
from pathlib import Path
from urllib.request import Request, build_opener, ProxyHandler, HTTPRedirectHandler

class NoRedirect(HTTPRedirectHandler):
    def redirect_request(self, *args, **kwargs):
        raise RuntimeError("Redirect blocked")

def answer(question, model, opener=None):
    if not model or "cloud" in model.lower():
        raise ValueError("Select a downloaded local model")
    opener = opener or build_opener(ProxyHandler({}), NoRedirect())
    payload = {"model": model, "stream": False, "messages": [
        {"role": "system", "content": "日本語で放射線技師の学習・研究を支援する。根拠が未確認なら明記し、出典を捏造しない。診断や患者個別の判断を確定しない。"},
        {"role": "user", "content": question}]}
    req = Request("http://127.0.0.1:11434/api/chat", data=json.dumps(payload).encode(), headers={"Content-Type": "application/json"})
    with opener.open(req, timeout=180) as response:
        result = json.load(response)
    return result["message"]["content"]

def save(question, response, path=None):
    path = Path(path) if path else Path.home() / "Library/Application Support/RadiologyAI/history.sqlite3"
    path.parent.mkdir(parents=True, exist_ok=True, mode=0o700)
    with sqlite3.connect(path) as db:
        db.execute("CREATE TABLE IF NOT EXISTS history (id INTEGER PRIMARY KEY, question TEXT NOT NULL, answer TEXT NOT NULL, created_at TEXT DEFAULT CURRENT_TIMESTAMP)")
        db.execute("INSERT INTO history(question, answer) VALUES (?, ?)", (question, response))
    path.chmod(0o600)

def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--model", required=True)
    parser.add_argument("--save", action="store_true", help="Opt in to local history")
    args = parser.parse_args()
    question = input("質問: ")
    response = answer(question, args.model)
    print(response)
    if args.save:
        save(question, response)

if __name__ == "__main__":
    main()
