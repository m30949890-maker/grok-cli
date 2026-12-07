#!/usr/bin/env python3
"""Grok CLI — a tiny command-line client for the xAI Grok API.

No dependencies. Reads XAI_API_KEY from the environment.
"""
import argparse, json, os, sys, urllib.request

API = "https://api.x.ai/v1/chat/completions"
DEFAULT_MODEL = "grok-4-latest"


def call(prompt: str, model: str, system: str | None, temperature: float) -> str:
    key = os.environ.get("XAI_API_KEY")
    if not key:
        sys.exit("error: set XAI_API_KEY first")

    messages = []
    if system:
        messages.append({"role": "system", "content": system})
    messages.append({"role": "user", "content": prompt})

    body = json.dumps({
        "model": model,
        "messages": messages,
        "temperature": temperature,
    }).encode()

    req = urllib.request.Request(
        API,
        data=body,
        headers={
            "Authorization": f"Bearer {key}",
            "Content-Type": "application/json",
        },
    )
    with urllib.request.urlopen(req, timeout=120) as r:
        data = json.loads(r.read().decode())
    return data["choices"][0]["message"]["content"]


def main():
    p = argparse.ArgumentParser(description="Ask Grok from your terminal")
    p.add_argument("prompt", nargs="?", help="prompt text; omit to read stdin")
    p.add_argument("-m", "--model", default=DEFAULT_MODEL)
    p.add_argument("-s", "--system", default=None)
    p.add_argument("-t", "--temperature", type=float, default=0.7)
    p.add_argument("--json", action="store_true", help="print raw JSON reply")
    a = p.parse_args()

    prompt = a.prompt or sys.stdin.read().strip()
    if not prompt:
        p.error("empty prompt")

    out = call(prompt, a.model, a.system, a.temperature)
    print(out if not a.json else json.dumps({"reply": out}, ensure_ascii=False))


if __name__ == "__main__":
    main()
