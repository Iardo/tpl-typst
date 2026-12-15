import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
AGENTS = ROOT / ".llms" / "AGENTS.md"
CHANGELOG = ROOT / "CHANGELOG.md"
GITIGNORE = ROOT / ".gitignore"
GITIGNORE_EXAMPLE = ROOT / ".gitignore.example"
README = ROOT / "readme.md"
README_EXAMPLE = ROOT / "readme.example.md"
RULE_STRUCTURE = ROOT / ".llms" / "rules" / "structure.md"
VERSION = ROOT / "version"


def is_template_clone():
    remote = subprocess.run(
        ["git", "config", "--get", "remote.origin.url"], cwd=ROOT, capture_output=True, text=True
    )
    # Inside a folder without its own .git, git would answer for a parent repository
    return (ROOT / ".git").exists() and "tpl-typst" in remote.stdout


if len(sys.argv) != 3:
    sys.exit('Usage: python run.py init <name> "<description>"')
if is_template_clone():
    sys.exit("This is the template repository, init only runs on a project created from it")
if not GITIGNORE_EXAMPLE.exists() or not README_EXAMPLE.exists():
    sys.exit("The example files are gone, this project was already initialized")

name, description = sys.argv[1], sys.argv[2]

readme = README_EXAMPLE.read_text(encoding="utf-8")
readme = readme.replace("{%name%}", name)
readme = readme.replace("{%description%}", description)

agents = AGENTS.read_text(encoding="utf-8")
agents = agents.replace("# TPL-Typst", f"# {name}")
agents = agents.replace("Typst template for design documents, the components come from `gui-typst`.", description)
agents = "".join(line for line in agents.splitlines(keepends=True) if "run.py init" not in line)

AGENTS.write_text(agents, encoding="utf-8", newline="\n")
README.write_text(readme, encoding="utf-8", newline="\n")
README_EXAMPLE.unlink()
RULE_STRUCTURE.unlink(missing_ok=True)
VERSION.write_text("designdoc 0.0.0\n", encoding="utf-8", newline="\n")
CHANGELOG.write_text("# Changelog\n\n## [Unreleased]\n", encoding="utf-8", newline="\n")
GITIGNORE_EXAMPLE.replace(GITIGNORE)

if not (ROOT / ".git").exists():
    subprocess.run(["git", "init"], cwd=ROOT, check=True)

print("Done. Check the holder in LICENSE, then run: python run.py setup")
