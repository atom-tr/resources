---
name: deslop
description: Remove AI-generated slop from the current diff (Bash/Python). Use when the user asks to clean up, deslop, or simplify recently written code.
---
# Remove AI slop

Scope: `git diff main...HEAD` plus the working tree (`git diff HEAD`). Use another base if the user names one.

## Remove
- Comments that restate the code or clash with local style (keep short header comments that explain purpose, in English)
- Redundant defensive checks on trusted paths
- Nested code that early returns / guard clauses can flatten
- Python: non-PEP 8 style; third-party libs where stdlib suffices
- Anything inconsistent with the surrounding file

## Fix, do not keep
- Swallowed errors (`|| true`, bare `except:`): handle them explicitly

## Guardrails
- Keep explicit error handling (`set -euo pipefail`, checked exit codes).
- Keep behavior unchanged unless fixing a clear bug.
- Minimal, focused edits. Never `git commit`.
- Final summary: 1-3 sentences.
