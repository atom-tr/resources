#!/usr/bin/env python3
"""Claude Code PreToolUse hook: block reads of .env files. Exit 2 = deny."""
import json
import os
import re
import sys

COMMAND_ENV_REGEX = re.compile(
    r'(?:^|[\s;|&`$(<>"\'])(?:\.?[/\\]|[a-zA-Z0-9_\-./\\~:]*[/\\])?\.env(?:\.[a-zA-Z0-9_.-]+)?(?=[\s;|&`$)<>"\']|$)'
)


def is_env_path(path: str) -> bool:
    base = os.path.basename(path.rstrip("/\\")) if path else ""
    return base == ".env" or base.startswith(".env.")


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
        if COMMAND_ENV_REGEX.search(command):
            deny(f"command touches a .env file: '{command}'.")

    sys.exit(0)


if __name__ == "__main__":
    main()
