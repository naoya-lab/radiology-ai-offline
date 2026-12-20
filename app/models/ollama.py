import json
from urllib.request import Request, build_opener, ProxyHandler, HTTPRedirectHandler

class NoRedirect(HTTPRedirectHandler):
    def redirect_request(self, *args, **kwargs):
        raise RuntimeError("Redirect blocked")

def require_installed_model(model, opener):
    req = Request("http://127.0.0.1:11434/api/tags")
    try:
        with opener.open(req, timeout=10) as response:
            result = json.load(response)
        models = result["models"]
        if not isinstance(models, list):
            raise ValueError("Invalid model list")
        names = set()
        for item in models:
            name = item["name"]
            if not isinstance(name, str) or not name:
                raise ValueError("Invalid model name")
            names.add(name)
    except (OSError, ValueError, KeyError, TypeError, RuntimeError) as exc:
        raise RuntimeError("Cannot verify installed models; question not sent") from exc
    if model not in names:
        raise ValueError("Model not installed; use exact name from ollama ls")

def local_opener():
    return build_opener(ProxyHandler({}), NoRedirect())

def chat(payload, opener):
    req = Request("http://127.0.0.1:11434/api/chat", data=json.dumps(payload).encode(), headers={"Content-Type": "application/json"})
    with opener.open(req, timeout=180) as response:
        result = json.load(response)
    return result["message"]["content"]
