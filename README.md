# resources
AI training resources

## Use these rules in Claude Code (every project)

Run once per environment (Windows and WSL each have their own `~/.claude`), and again after `git pull`:

```bash
# WSL / Linux
python3 .agents/scripts/install_claude.py --dry-run && python3 .agents/scripts/install_claude.py
```

```powershell
# Windows (use the Python that should run the hook)
python .agents\scripts\install_claude.py
```

It copies `GLOBAL.md` and `.agents/rules/*.md` to `~/.claude/rules/resources/` and registers the `.env`-blocking `PreToolUse` hook in `~/.claude/settings.json` (a timestamped backup is kept). Verify with `/memory` in a new session.

Skills in `.agents/skills/` are meant to be uploaded as claude.ai account skills, which sync to every signed-in machine.
