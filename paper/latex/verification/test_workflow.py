"""Exercise edit, rebuild, verification, and stale-source rejection."""

from __future__ import annotations

import shutil
import subprocess
import tempfile
from pathlib import Path

HERE = Path(__file__).resolve().parent
PAPER = HERE.parents[1]


def run(script: str, root: Path) -> subprocess.CompletedProcess:
    return subprocess.run(
        ["python3", script],
        cwd=root / "paper/latex",
        text=True,
        capture_output=True,
        check=False,
    )


with tempfile.TemporaryDirectory(prefix="as-one-paper-") as temporary:
    root = Path(temporary)
    shutil.copytree(PAPER, root / "paper")
    (root / "docs").symlink_to(PAPER.parent / "docs", target_is_directory=True)
    latex = root / "paper/latex"
    asset = root / "paper/manuscript/assets/workflow-test.svg"
    asset.write_text(
        '<svg xmlns="http://www.w3.org/2000/svg" width="120" height="40">'
        '<rect width="120" height="40" fill="white"/>'
        '<text x="8" y="25">Workflow test</text></svg>',
        encoding="utf-8",
    )
    introduction = root / "paper/manuscript/sections/01-introduction.md"
    introduction.write_text(
        introduction.read_text(encoding="utf-8")
        + "\n![Workflow asset](../assets/workflow-test.svg)\n",
        encoding="utf-8",
    )
    built = run("build.py", root)
    assert built.returncode == 0, built.stdout + built.stderr
    assert (latex / "sources/assets/workflow-test.pdf").is_file()
    verified = run("verification/verify.py", root)
    assert verified.returncode == 0, verified.stdout + verified.stderr

    abstract = root / "paper/manuscript/abstract.md"
    original = abstract.read_bytes()
    abstract.write_text(
        abstract.read_text(encoding="utf-8") + "\n\nStale-source probe.\n",
        encoding="utf-8",
    )
    stale = run("verification/verify.py", root)
    assert stale.returncode != 0 and "rebuild first" in stale.stderr
    abstract.write_bytes(original)

    rebuilt = run("build.py", root)
    assert rebuilt.returncode == 0, rebuilt.stderr
    clean = run("verification/verify.py", root)
    assert clean.returncode == 0, clean.stdout + clean.stderr

print("paper edit/rebuild, stale rejection, and verification passed")
