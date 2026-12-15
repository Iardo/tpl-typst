import os
import shutil
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
VENDORS = {
    "vendormod/gui-typst": "https://github.com/Iardo/gui-typst",
}


def git(*args):
    return subprocess.run(["git", *args], cwd=ROOT, capture_output=True, text=True)


def run(*args):
    print(f"git {' '.join(args)}")
    subprocess.run(["git", *args], cwd=ROOT, check=True)


def update_clone(path):
    if not (ROOT / path / ".git").exists():
        print(f"{path}: not a git repository, skipped")
        return
    if git("-C", path, "status", "--porcelain").stdout.strip():
        print(f"{path}: has local changes, skipped")
        return

    before = git("-C", path, "rev-parse", "--short", "HEAD").stdout.strip()
    # The remote history can be rewritten, so the clone follows it and does not merge
    run("-C", path, "fetch", "--quiet", "origin")
    run("-C", path, "reset", "--quiet", "--hard", "@{upstream}")
    after = git("-C", path, "rev-parse", "--short", "HEAD").stdout.strip()
    print(f"{path}: {'up to date' if before == after else f'{before} -> {after}'}")


def fetch_vendor(path, url):
    folder = ROOT / path
    if git("ls-files", "--stage", "--", path).stdout.startswith("160000"):
        # A registered submodule moves to the latest commit, the project then records it
        run("submodule", "update", "--init", "--remote", "--recursive", "--", path)
    elif folder.is_dir() and any(folder.iterdir()):
        update_clone(path)
    # The template ignores .gitmodules, so it only clones and never registers a submodule
    elif git("check-ignore", "-q", ".gitmodules").returncode == 0:
        run("clone", url, path)
    else:
        # The path is ignored, so git refuses to add the submodule without force
        run("submodule", "add", "--force", url, path)


def link_llms():
    if os.name == "nt":
        subprocess.run(["cmd", "/c", str(ROOT / ".llms" / "linkdirs.bat")], check=True)
        return

    # linkdirs.sh would create the link inside a real folder instead of replacing it
    for name in (".claude", ".roo"):
        folder = ROOT / name
        if folder.is_dir() and not folder.is_symlink():
            print(f"{name}: is a real folder, links skipped")
            return
    subprocess.run(["bash", str(ROOT / ".llms" / "linkdirs.sh")], check=True)


for path, url in VENDORS.items():
    fetch_vendor(path, url)
link_llms()

if not shutil.which("typst"):
    print("typst is not installed, you need it to build the documents")
