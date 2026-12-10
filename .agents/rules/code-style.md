---
trigger: glob
globs: "**/*.sh, **/*.bash, **/*.zsh, **/*.py, **/*.md, **/*.yaml, **/*.yml"
paths:
  - "**/*.sh"
  - "**/*.bash"
  - "**/*.zsh"
  - "**/*.py"
  - "**/*.md"
  - "**/*.yaml"
  - "**/*.yml"
description: Code style and comment standards
---

- Comments in English only.
- No explanatory or context comments (design rationale, "same setup as", env/cluster labels, test notes); code is the source of truth. Comment only for real warnings (e.g. "changing this replaces the NLB"). Reasoning belongs in the worklog/ticket.
- Bash: prefer readable 1-liners; scripts only when logic requires.
- Python: PEP 8; prefer stdlib over third-party unless standard.
- Handle errors explicitly; no silent failures.
- YAML: zero-indented sequences (`key:` then `- item` at the same indent) for new files; in existing files follow the file's current style.
