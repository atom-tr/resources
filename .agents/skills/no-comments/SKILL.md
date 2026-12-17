---
name: no-comments
description: Remove unnecessary comments from the current diff. Use only when the user explicitly asks to strip or reduce comments.
---
# No comments

Scope: `git diff main...HEAD` plus the working tree.

1. List comments added in scope.
2. Delete comments that restate code, narrate the change ("added X"), or are commented-out dead code.
3. Keep: comments explaining a non-obvious why, constraint comments ("do not remove"), the one-line purpose header, shebangs, and lint/type directives (`# shellcheck`, `# noqa`, `# type:`).
4. For a kept constraint that a type, test, or lint could enforce, offer the cheapest encoding. Apply only after approval.
5. Never change code. Report: comments deleted, constraints kept, encoding offers.
