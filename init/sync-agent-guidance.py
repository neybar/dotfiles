"""Install a shared Markdown block without replacing personal instructions."""
from pathlib import Path
from tempfile import NamedTemporaryFile
import os
import sys

home = Path(sys.argv[1])
start = "<!-- BEGIN dotfiles:beads-init -->"
end = "<!-- END dotfiles:beads-init -->"
text = Path(__file__).with_name("agent-guidance.md").read_text(encoding="utf8")
block = f"{start}\n{text}{end}"
updates = {}
for name in (".codex/AGENTS.md", ".claude/CLAUDE.md", ".gemini/GEMINI.md", ".grok/AGENTS.md"):
    path = home / name
    if path.is_symlink():
        sys.exit(f"Refusing to replace symlink: {path}")
    old = path.read_bytes().decode("utf8") if path.exists() else ""
    if start in old or end in old:
        if old.count(start) != 1 or old.count(end) != 1 or old.index(start) >= old.index(end):
            sys.exit(f"Check managed block markers in {path}")
        new = old[:old.index(start)] + block + old[old.index(end) + len(end):]
    else:
        new = old + ("\n\n" if old else "") + block + "\n"
    if old != new:
        updates[path] = new

for path, new in updates.items():
    path.parent.mkdir(parents=True, exist_ok=True)
    with NamedTemporaryFile(dir=path.parent, delete=False) as tmp:
        tmp.write(new.encode("utf8"))
    if path.exists():
        os.chmod(tmp.name, path.stat().st_mode & 0o777)
    os.replace(tmp.name, path)
