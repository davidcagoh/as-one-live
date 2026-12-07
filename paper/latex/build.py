"""Build the canonical Markdown paper into a XeLaTeX PDF."""

from __future__ import annotations

import hashlib
import json
import os
import re
import shutil
import subprocess
from pathlib import Path

os.environ["SOURCE_DATE_EPOCH"] = "1793923200"
os.environ["FORCE_SOURCE_DATE"] = "1"
os.environ["TZ"] = "UTC"

HERE = Path(__file__).resolve().parent
PAPER = HERE.parent
MANUSCRIPT = PAPER / "manuscript"
SOURCES = HERE / "sources"
BUILD = HERE / "build"
SECTIONS = [
    "01-introduction.md",
    "02-related-work.md",
    "03-protocol-and-methods.md",
    "04-results.md",
    "05-discussion.md",
    "06-conclusion.md",
    "appendix.md",
]
ASSET_SUFFIXES = {".pdf", ".png", ".jpg", ".jpeg", ".svg"}
PDF_NAME = "as-one-paper.pdf"


def run(args: list[str], **kwargs) -> subprocess.CompletedProcess:
    return subprocess.run(
        args, cwd=HERE, check=True, text=True, **kwargs,
    )


def sha256(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def heading_slug(text: str) -> str:
    return re.sub(r"[^a-z0-9]+", "-", text.casefold()).strip("-")


def section_anchors() -> dict[str, str]:
    anchors = {}
    for name in SECTIONS:
        text = (MANUSCRIPT / "sections" / name).read_text(encoding="utf-8")
        heading = re.search(r"^#\s+(.+)$", text, re.MULTILINE)
        if heading is None:
            raise ValueError(f"{name} needs a level-one heading")
        anchors[name] = heading_slug(heading[1])
    return anchors


def rewrite_links(
    text: str,
    anchors: dict[str, str],
) -> str:
    def replace(match: re.Match) -> str:
        label, target = match[1], match[2]
        path, marker, fragment = target.partition("#")
        name = Path(path).name
        if path.endswith(".md") and name in anchors:
            destination = "#" + (fragment or anchors[name])
        elif path.startswith("../assets/"):
            asset = Path(path).name
            suffix = Path(asset).suffix.lower()
            if suffix not in ASSET_SUFFIXES:
                raise ValueError(f"Unsupported asset type: {asset}")
            generated = Path(asset).with_suffix(
                ".pdf" if suffix == ".svg" else suffix
            ).as_posix()
            destination = "sources/assets/" + generated
            if marker:
                destination += "#" + fragment
        else:
            destination = target
        return f"[{label}]({destination})"

    return re.sub(r"\[([^\]\n]+)\]\(([^)]+)\)", replace, text)


def prepare_section(
    name: str,
    anchors: dict[str, str],
) -> str:
    text = (MANUSCRIPT / "sections" / name).read_text(encoding="utf-8")
    prefix = Path(name).stem[:2]
    text = re.sub(
        r"\[\^([^\]]+)\]",
        lambda match: f"[^{prefix}-{match[1]}]",
        text,
    )
    return rewrite_links(text, anchors)


def snapshot_sources() -> None:
    for folder in (SOURCES, BUILD):
        if folder.exists():
            shutil.rmtree(folder)
    (SOURCES / "sections").mkdir(parents=True)
    (SOURCES / "assets").mkdir(parents=True)
    BUILD.mkdir(parents=True)

    for name in SECTIONS:
        shutil.copyfile(
            MANUSCRIPT / "sections" / name,
            SOURCES / "sections" / name,
        )
    shutil.copyfile(MANUSCRIPT / "abstract.md", SOURCES / "abstract.md")
    shutil.copyfile(MANUSCRIPT / "references.bib", SOURCES / "references.bib")

    for asset in sorted((MANUSCRIPT / "assets").iterdir()):
        if not asset.is_file() or asset.suffix.lower() not in ASSET_SUFFIXES:
            continue
        if asset.suffix.lower() == ".svg":
            destination = SOURCES / "assets" / asset.with_suffix(".pdf").name
            run([
                "rsvg-convert",
                "-f", "pdf",
                "-o", str(destination),
                str(asset),
            ])
        else:
            shutil.copyfile(asset, SOURCES / "assets" / asset.name)


def citation_keys(markdown: str) -> list[str]:
    ast = json.loads(run(
        ["pandoc", "-f", "markdown", "-t", "json"],
        input=markdown,
        capture_output=True,
    ).stdout)
    keys = []

    def walk(node: object) -> None:
        if isinstance(node, dict):
            if node.get("t") == "Cite":
                keys.extend(citation["citationId"] for citation in node["c"][0])
            for value in node.values():
                walk(value)
        elif isinstance(node, list):
            for value in node:
                walk(value)

    walk(ast)
    return keys


def bibliography_keys() -> set[str]:
    entries = json.loads(run(
        ["pandoc", "sources/references.bib", "-f", "biblatex", "-t", "csljson"],
        capture_output=True,
    ).stdout)
    keys = [entry["id"] for entry in entries]
    if len(keys) != len(set(keys)):
        raise ValueError("Duplicate bibliography keys")
    return set(keys)


def verify_citations(markdown: str) -> set[str]:
    used = set(citation_keys(markdown))
    missing = used - bibliography_keys()
    if missing:
        raise ValueError(f"Unknown citation keys: {sorted(missing)}")
    return used


def normalize_references() -> None:
    path = BUILD / "body.tex"
    text = path.read_text(encoding="utf-8")
    text = text.replace(
        r"\begin{CSLReferences}{1}{1}",
        "\\clearpage\n\\section*{References}\n\\begin{CSLReferences}{1}{1}",
        1,
    )
    text = re.sub(
        r"\\bibitem\[\\citeproctext\]\{([^}]+)\}",
        lambda match: (
            r"\item[]\phantomsection\label{" + match[1] + "}"
        ),
        text,
    )
    path.write_text(text, encoding="utf-8")


def build_manifest() -> None:
    logical_inputs = [
        MANUSCRIPT / "abstract.md",
        MANUSCRIPT / "references.bib",
        *(MANUSCRIPT / "sections" / name for name in SECTIONS),
    ]
    generated = [
        SOURCES / "abstract.md",
        SOURCES / "references.bib",
        *(SOURCES / "sections" / name for name in SECTIONS),
        HERE / "citation-input.md",
        HERE / "main.tex",
        HERE / "build.py",
        HERE / "verification/verify.py",
        BUILD / "abstract.tex",
        BUILD / "assembled.md",
        BUILD / "body.tex",
        BUILD / "main.aux",
        BUILD / "main.log",
        BUILD / "main.pdf",
        HERE / PDF_NAME,
    ]
    generated.extend(
        sorted(path for path in (SOURCES / "assets").iterdir() if path.is_file())
    )
    manifest = {
        "canonical": {
            str(path.relative_to(PAPER)): sha256(path) for path in logical_inputs
        },
        "generated": {
            str(path.relative_to(HERE)): sha256(path) for path in generated
        },
    }
    (HERE / "verification/source-hashes.json").write_text(
        json.dumps(manifest, indent=2) + "\n",
        encoding="utf-8",
    )


def main() -> int:
    anchors = section_anchors()
    snapshot_sources()
    body = "\n\n".join(
        prepare_section(name, anchors) for name in SECTIONS[:-1]
    )
    body += (
        "\n\n```{=latex}\n\\appendix\n```\n\n"
        + prepare_section(SECTIONS[-1], anchors)
    )
    (HERE / "citation-input.md").write_text(body, encoding="utf-8")
    used = verify_citations(body)
    (BUILD / "assembled.md").write_text(body, encoding="utf-8")
    run([
        "pandoc",
        "build/assembled.md",
        "-f", "markdown+raw_tex+footnotes+tex_math_dollars",
        "--citeproc",
        "--bibliography=sources/references.bib",
        "--top-level-division=section",
        "--number-sections",
        "-t", "latex",
        "-o", "build/body.tex",
    ])
    normalize_references()
    run([
        "pandoc",
        "sources/abstract.md",
        "-f", "markdown",
        "-t", "latex",
        "-o", "build/abstract.tex",
    ])
    run([
        "latexmk",
        "-xelatex",
        "-interaction=nonstopmode",
        "-halt-on-error",
        "-file-line-error",
        "-outdir=build",
        "main.tex",
    ])
    log = (BUILD / "main.log").read_text(errors="replace")
    if re.search(
        r"undefined references|undefined citations|multiply defined|Missing character",
        log,
        re.IGNORECASE,
    ):
        raise RuntimeError("LaTeX reported unresolved references, citations, or glyphs")
    shutil.copyfile(BUILD / "main.pdf", HERE / PDF_NAME)
    (HERE / "verification").mkdir(exist_ok=True)
    build_manifest()
    print(
        f"Built {PDF_NAME}: {len(used)} cited works, "
        f"{len(SECTIONS)} source sections"
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
