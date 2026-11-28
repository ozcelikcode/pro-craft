#!/usr/bin/env python3
"""Block Write/Edit tool calls whose new content contains a high-confidence secret.

Reads the PreToolUse hook payload from stdin. Exit 2 blocks the call and shows stderr to Claude.
Any unexpected input or error exits 0, so a broken payload never blocks normal work.
Only patterns with very low false-positive rates are listed; generic "password=" style matches are left to
dedicated scanners such as gitleaks in CI.
"""

import json
import re
import sys

PATTERNS = {
    "private key block": r"-----BEGIN (?:RSA |EC |DSA |OPENSSH |PGP |ENCRYPTED )?PRIVATE KEY-----",
    "AWS access key id": r"\b(?:AKIA|ASIA)[0-9A-Z]{16}\b",
    "GitHub token": r"\b(?:ghp|gho|ghu|ghs|ghr)_[A-Za-z0-9]{36}\b|\bgithub_pat_[A-Za-z0-9_]{60,}\b",
    "Anthropic API key": r"\bsk-ant-[A-Za-z0-9_-]{32,}",
    "OpenAI API key": r"\bsk-(?:proj-|svcacct-)?[A-Za-z0-9_-]{40,}",
    "Stripe live key": r"\b(?:sk|rk)_live_[A-Za-z0-9]{20,}\b",
    "Slack token": r"\bxox[abposr]-[A-Za-z0-9-]{10,}\b",
    "Google API key": r"\bAIza[0-9A-Za-z_-]{35}\b",
}


def new_text(tool_input: dict) -> str:
    parts = [tool_input.get("content", ""), tool_input.get("new_string", "")]
    for edit in tool_input.get("edits", []) or []:
        if isinstance(edit, dict):
            parts.append(edit.get("new_string", ""))
    return "\n".join(p for p in parts if isinstance(p, str))


def main() -> int:
    try:
        payload = json.load(sys.stdin)
        tool_input = payload.get("tool_input") or {}
        text = new_text(tool_input)
    except Exception:
        return 0

    found = [name for name, pattern in PATTERNS.items() if re.search(pattern, text)]
    if not found:
        return 0

    path = tool_input.get("file_path", "the file")
    print(
        f"pro-craft secret-guard blocked writing to {path}: it contains what looks like a {', '.join(found)}. "
        "Do not put secrets in files. Read them from environment variables or a secret manager and use a "
        "placeholder in examples (for example .env.example). If this is a public test fixture, use an "
        "obviously fake value that does not match the real format.",
        file=sys.stderr,
    )
    return 2


if __name__ == "__main__":
    sys.exit(main())
