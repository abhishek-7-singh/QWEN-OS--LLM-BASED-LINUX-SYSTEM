import os, json
from flask import Flask, request, jsonify
import requests, yaml

BASE = os.path.dirname(os.path.abspath(__file__))
CONF = os.path.join(os.path.dirname(BASE), "config", "config.yaml")
with open(CONF, "r") as f:
    cfg = yaml.safe_load(f)

OLLAMA_HOST = cfg["ollama"]["host"].rstrip("/")
OLLAMA_MODEL = cfg["ollama"]["model"]
OLLAMA_MODE = cfg["ollama"].get("mode", "generate")

app = Flask(__name__)

SYSTEM_NL2BASH = """You are a command-generation assistant for Linux.
Return ONLY a compact JSON object with keys:
- "commands": array of safe bash commands to accomplish the task
- "explain": one-sentence rationale
Never include extra text or markdown; only a single valid JSON object.
Follow these safety rules:
- Prefer read-only and diagnostic commands first (e.g., apt-cache, --dry-run)
- Use 'sudo' only when truly required and avoid destructive operations
- Chain commands minimally; split into multiple lines when appropriate
"""

def ollama_generate(prompt):
    url = f"{OLLAMA_HOST}/api/generate"
    payload = {"model": OLLAMA_MODEL, "prompt": prompt, "stream": False, "options": {"temperature": 0.1}}
    r = requests.post(url, json=payload, timeout=600)
    r.raise_for_status()
    return r.json().get("response", "")

def ollama_chat(messages):
    url = f"{OLLAMA_HOST}/api/chat"
    payload = {"model": OLLAMA_MODEL, "messages": messages, "stream": False}
    r = requests.post(url, json=payload, timeout=600)
    r.raise_for_status()
    return r.json().get("message", {}).get("content", "")

@app.post("/nl2bash")
def nl2bash():
    data = request.get_json(force=True)
    task = data.get("task", "").strip()
    if not task:
        return jsonify({"error": "no task"}), 400
    user = f"Task: {task}\nRespond in JSON as specified."
    if OLLAMA_MODE == "chat":
        messages = [{"role": "system", "content": SYSTEM_NL2BASH}, {"role": "user", "content": user}]
        text = ollama_chat(messages)
    else:
        text = ollama_generate(SYSTEM_NL2BASH + "\n" + user)
    s, e = text.find("{"), text.rfind("}")
    if s != -1 and e != -1 and e > s:
        try:
            return jsonify(json.loads(text[s:e+1]))
        except Exception:
            pass
    return jsonify({"commands": [], "explain": "Could not parse JSON.", "raw": text})

@app.post("/ask")
def ask():
    data = request.get_json(force=True)
    question = data.get("question", "").strip()
    context = data.get("context", "").strip()
    if not question and not context:
        return jsonify({"error": "no input"}), 400
    prompt = f"Answer briefly and helpfully.\nContext:\n{context}\n\nQuestion:\n{question}\n"
    if OLLAMA_MODE == "chat":
        messages = [{"role": "system", "content": "You are a concise, helpful local assistant."}, {"role": "user", "content": prompt}]
        text = ollama_chat(messages)
    else:
        text = ollama_generate(prompt)
    return jsonify({"answer": text})

if __name__ == "__main__":
    app.run(host="127.0.0.1", port=8755, debug=False)
