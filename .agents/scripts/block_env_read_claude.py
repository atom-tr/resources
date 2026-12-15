#!/usr/bin/env python3
"""Claude Code PreToolUse hook: block reads of real .env files. Exit 2 = deny.

Template files such as .env.example, .env.sample or .env.template are allowed.
"""
import json
import os
import re
import sys

COMMAND_ENV_REGEX = re.compile(
    r'(?:^|[\s;|&`$(<>"\'])(?:\.?[/\\]|[a-zA-Z0-9_\-./\\~:]*[/\\])?(\.env(?:\.[a-zA-Z0-9_.-]+)?)(?=[\s;|&`$)<>"\']|$)'
)


# Last suffix of a template file, e.g. ".env.example" or ".env.local.sample"
TEMPLATE_SUFFIXES = {"example", "examples", "sample", "template", "tmpl", "tpl", "dist", "defaults"}


def is_real_env_name(base: str) -> bool:
    if base == ".env":
        return True
    if not base.startswith(".env."):
        return False
    return base.rsplit(".", 1)[-1].lower() not in TEMPLATE_SUFFIXES


def is_env_path(path: str) -> bool:
    # Split on both separators so Windows paths work on any OS
    base = re.split(r"[/\\]", path.rstrip("/\\"))[-1] if path else ""
    return is_real_env_name(base)


def deny(reason: str) -> None:
    print(f"BLOCKED: {reason}", file=sys.stderr)
    sys.exit(2)


def main() -> None:
    try:
        data = json.load(sys.stdin)
    except json.JSONDecodeError:
        sys.exit(0)

    tool = data.get("tool_name", "")
    args = data.get("tool_input", {}) or {}

    if tool in ("Read", "Edit", "Write", "NotebookEdit"):
        path = args.get("file_path") or args.get("notebook_path") or ""
        if is_env_path(path):
            deny(f"access to environment file '{path}' is denied.")
    elif tool == "Grep":
        for key in ("path", "glob"):
            if is_env_path(args.get(key) or ""):
                deny(f"searching environment file '{args.get(key)}' is denied.")
    elif tool in ("Bash", "PowerShell"):
        command = args.get("command", "")
        if any(is_real_env_name(m.group(1)) for m in COMMAND_ENV_REGEX.finditer(command)):
            deny(f"command touches a .env file: '{command}'.")

    sys.exit(0)


if __name__ == "__main__":
    main()
