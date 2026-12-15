#!/usr/bin/env python3
"""Install this repo's agent rules into the user-level Claude Code config.

What it does (idempotent, safe to re-run after `git pull`):
  1. Copies GLOBAL.md and .agents/rules/*.md into ~/.claude/rules/resources/
     (user-level rules load in every project on this machine).
  2. Copies the .env-blocking hook to ~/.claude/hooks/ and registers it as a
     PreToolUse hook in ~/.claude/settings.json (other settings are kept).

Run with the Python that should execute the hook:
  WSL/Linux:  python3 .agents/scripts/install_claude.py [--dry-run]
  Windows:    python .agents\\scripts\\install_claude.py [--dry-run]
"""
import argparse
import json
import shutil
import sys
import time
from pathlib import Path

REPO_DIR = Path(__file__).resolve().parents[2]
CLAUDE_DIR = Path.home() / ".claude"
RULES_DST = CLAUDE_DIR / "rules" / "resources"
HOOKS_DST = CLAUDE_DIR / "hooks"
SETTINGS = CLAUDE_DIR / "settings.json"

HOOK_NAME = "block_env_read_claude.py"
HOOK_MATCHER = "Read|Edit|Write|NotebookEdit|Grep|Bash|PowerShell"


def log(msg: str) -> None:
    print(f"[install-claude] {msg}")


def write_lf(src: Path, dst: Path, dry: bool) -> None:
    # Normalize to LF with a single trailing newline (Windows checkouts may be CRLF)
    text = src.read_text(encoding="utf-8").replace("\r\n", "\n").rstrip("\n") + "\n"
    log(f"write {dst}")
    if not dry:
        dst.write_bytes(text.encode("utf-8"))


def install_rules(dry: bool) -> None:
    rules_src = REPO_DIR / ".agents" / "rules"
    if not rules_src.is_dir():
        sys.exit(f"[install-claude] ERROR: {rules_src} not found")
    # RULES_DST is owned by this script only; recreate it so removed rules disappear
    if RULES_DST.exists():
        log(f"reset {RULES_DST}")
        if not dry:
            shutil.rmtree(RULES_DST)
    if not dry:
        RULES_DST.mkdir(parents=True, exist_ok=True)
    write_lf(REPO_DIR / "GLOBAL.md", RULES_DST / "global.md", dry)
    for rule in sorted(rules_src.glob("*.md")):
        write_lf(rule, RULES_DST / rule.name, dry)


def install_hook(dry: bool) -> None:
    hook_src = REPO_DIR / ".agents" / "scripts" / HOOK_NAME
    hook_dst = HOOKS_DST / HOOK_NAME
    if not dry:
        HOOKS_DST.mkdir(parents=True, exist_ok=True)
    write_lf(hook_src, hook_dst, dry)

    settings = {}
    if SETTINGS.exists():
        raw = SETTINGS.read_text(encoding="utf-8")
        if raw.strip():
            try:
                settings = json.loads(raw)
            except json.JSONDecodeError as exc:
                sys.exit(f"[install-claude] ERROR: invalid JSON in {SETTINGS}: {exc}")
    if not isinstance(settings, dict):
        sys.exit(f"[install-claude] ERROR: {SETTINGS} is not a JSON object")

    # Exec form (command + args): no shell, so paths work the same on Windows and Linux
    entry = {
        "matcher": HOOK_MATCHER,
        "hooks": [{"type": "command", "command": sys.executable, "args": [str(hook_dst)]}],
    }
    pre = settings.setdefault("hooks", {}).setdefault("PreToolUse", [])
    # Drop any previous entry of this hook, then add the current one
    kept = [
        e for e in pre
        if not any(HOOK_NAME in json.dumps(h) for h in e.get("hooks", []))
    ]
    new_pre = kept + [entry]
    if new_pre == pre:
        log(f"{SETTINGS} already up to date")
        return
    settings["hooks"]["PreToolUse"] = new_pre

    if SETTINGS.exists():
        backup = SETTINGS.with_name(f"settings.json.bak-{time.strftime('%Y%m%d%H%M%S')}")
        log(f"backup {SETTINGS} -> {backup}")
        if not dry:
            shutil.copy2(SETTINGS, backup)
    log(f"register PreToolUse hook in {SETTINGS}")
    if not dry:
        SETTINGS.write_bytes((json.dumps(settings, indent=2) + "\n").encode("utf-8"))


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--dry-run", action="store_true", help="print actions without writing")
    args = parser.parse_args()
    install_rules(args.dry_run)
    install_hook(args.dry_run)
    log("done; start a new Claude Code session and run /memory to verify")


if __name__ == "__main__":
    main()
