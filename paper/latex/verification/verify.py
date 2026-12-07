"""Verify canonical Markdown, generated LaTeX, and the compiled paper."""

from __future__ import annotations

import hashlib
import json
import re
import subprocess
from pathlib import Path

import fitz

HERE = Path(__file__).resolve().parent
LATEX = HERE.parent
PAPER = LATEX.parent
MANUSCRIPT = PAPER / "manuscript"
SOURCES = LATEX / "sources"
BUILD = LATEX / "build"
SECTIONS = [
    "01-introduction.md",
    "02-related-work.md",
    "03-protocol-and-methods.md",
    "04-results.md",
    "05-discussion.md",
    "06-conclusion.md",
    "appendix.md",
]


def sha256(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def pandoc_citation_keys(markdown: str) -> list[str]:
    output = subprocess.run(
        ["pandoc", "-f", "markdown", "-t", "json"],
        input=markdown,
        text=True,
        capture_output=True,
        check=True,
    ).stdout
    ast = json.loads(output)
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
    output = subprocess.run(
        [
            "pandoc",
            str(MANUSCRIPT / "references.bib"),
            "-f", "biblatex",
            "-t", "csljson",
        ],
        text=True,
        capture_output=True,
        check=True,
    ).stdout
    keys = [entry["id"] for entry in json.loads(output)]
    if len(keys) != len(set(keys)):
        raise RuntimeError("Duplicate bibliography keys")
    return set(keys)


def verify_manifest() -> None:
    manifest = json.loads(
        (HERE / "source-hashes.json").read_text(encoding="utf-8")
    )
    for relative, expected in manifest["canonical"].items():
        if sha256(PAPER / relative) != expected:
            raise RuntimeError(f"Canonical source changed; rebuild first: {relative}")
    for relative, expected in manifest["generated"].items():
        if sha256(LATEX / relative) != expected:
            raise RuntimeError(f"Generated artifact changed; rebuild first: {relative}")
    for name in SECTIONS:
        if (
            (SOURCES / "sections" / name).read_bytes()
            != (MANUSCRIPT / "sections" / name).read_bytes()
        ):
            raise RuntimeError(f"Section snapshot differs from canonical: {name}")
    if (
        (SOURCES / "abstract.md").read_bytes()
        != (MANUSCRIPT / "abstract.md").read_bytes()
    ):
        raise RuntimeError("Abstract snapshot differs from canonical source")


def verify_citations() -> set[str]:
    source = "\n".join(
        (MANUSCRIPT / "sections" / name).read_text(encoding="utf-8")
        for name in SECTIONS
    )
    used = set(pandoc_citation_keys(source))
    missing = used - bibliography_keys()
    if missing:
        raise RuntimeError(f"Unknown citation keys: {sorted(missing)}")
    body_tex = (BUILD / "body.tex").read_text(encoding="utf-8")
    if r"\citeproctext" in body_tex:
        raise RuntimeError("Generated bibliography still contains citeproctext")
    for key in used:
        if f"ref-{key}" not in body_tex:
            raise RuntimeError(f"Citation missing from generated LaTeX: {key}")
    return used


def verify_markdown() -> None:
    for name in SECTIONS:
        text = (MANUSCRIPT / "sections" / name).read_text(encoding="utf-8")
        definitions = re.findall(r"^\[\^([^\]]+)\]:", text, re.MULTILINE)
        uses = re.findall(r"\[\^([^\]]+)\](?!:)", text)
        if len(definitions) != len(set(definitions)):
            raise RuntimeError(f"Duplicate footnote in {name}")
        if set(definitions) != set(uses):
            raise RuntimeError(f"Unused or undefined footnote in {name}")
        for target in re.findall(r"\]\(([^)]+)\)", text):
            if re.match(r"(?:https?://|#|mailto:)", target):
                continue
            path = target.split("#", 1)[0]
            if not (MANUSCRIPT / "sections" / path).exists():
                raise RuntimeError(f"Broken local source link in {name}: {target}")


def verify_pdf() -> tuple[int, int]:
    pdf_path = LATEX / "as-one-paper.pdf"
    with fitz.open(pdf_path) as pdf:
        if not pdf or len(pdf) == 0:
            raise RuntimeError("Compiled PDF has no pages")
        pdf_text = "\n".join(page.get_text() for page in pdf)
        if "As One as a Behavioral Probe" not in pdf_text:
            raise RuntimeError("Compiled PDF is missing the title")
        links = [link for page in pdf for link in page.get_links()]
        if not links:
            raise RuntimeError("Compiled PDF has no links")
        if any(
            link["kind"] in (fitz.LINK_GOTO, fitz.LINK_NAMED)
            and not 0 <= link["page"] < len(pdf)
            for link in links
            if link.get("page") is not None
        ):
            raise RuntimeError("Compiled PDF has an invalid internal destination")
        pages = len(pdf)
    return pages, len(links)


def verify_log() -> None:
    log = (BUILD / "main.log").read_text(errors="replace")
    if re.search(
        r"undefined references|undefined citations|multiply defined|"
        r"Missing character|Overfull",
        log,
        re.IGNORECASE,
    ):
        raise RuntimeError("LaTeX log contains unresolved references or layout errors")


def main() -> int:
    verify_manifest()
    used = verify_citations()
    verify_markdown()
    pages, links = verify_pdf()
    verify_log()
    result = {
        "sources": len(SECTIONS) + 2,
        "citations": len(used),
        "pdf_pages": pages,
        "pdf_links": links,
        "status": "pass",
    }
    (HERE / "verification.json").write_text(
        json.dumps(result, indent=2) + "\n",
        encoding="utf-8",
    )
    print(json.dumps(result, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
