# As One Paper

The paper uses a generated-publication workflow adapted from the
H3L/Unilever report:

- Edit only canonical Markdown under `manuscript/`.
- Track prose citations with Pandoc keys, for example
  `[@cazalets2025human]`.
- Use Markdown footnotes such as `[^source]` with a matching
  `[^source]: ...` definition in the same section.
- Put images in `manuscript/assets/` and reference them as
  `![Caption](../assets/file.svg)`.
- Treat `latex/sources/` and `latex/build/` as generated snapshots.
- Compile and verify from the repository root.

```bash
python3 paper/latex/build.py
python3 paper/latex/verification/verify.py
python3 paper/latex/verification/test_workflow.py
```

The build:

1. copies canonical sections, abstract, bibliography, and assets into
   `latex/sources/`;
2. namespaces footnotes by section;
3. rewrites cross-section and image links;
4. validates citation keys against `references.bib`;
5. generates LaTeX with Pandoc and compiles it with XeLaTeX;
6. records hashes for canonical inputs and generated artifacts.

Required tools are Pandoc, latexmk/XeLaTeX, `rsvg-convert`, and
PyMuPDF (installed by the project's `paper` optional dependency).

The verifier rejects stale sources, changed generated artifacts,
undefined or unused footnotes, broken local links, unknown citation
keys, missing PDF output, and LaTeX errors. The resulting PDF is
`latex/as-one-paper.pdf`.

The inspection artifact is `latex/as-one-paper.pdf`. Reproduction details,
environment versions, data provenance, exclusions, and licensing are in
[reproducibility.md](reproducibility.md). Verification evidence is in
[verification-report.md](verification-report.md). The four review perspectives
and consolidated dispositions are in
[review-disposition.md](review-disposition.md).

## Layout

```text
paper/
  manuscript/
    abstract.md
    references.bib
    sections/
    assets/
  latex/
    main.tex
    build.py
    verification/
```

`main.tex` controls layout and metadata. Do not edit files in
`latex/sources/` or `latex/build/`; both are reconstructed.

## Drafting Boundary

The section files are scaffolds, not a claim-complete draft. Before
Introduction, Related Work, or Abstract prose is treated as final, lock
the empirical claim graph and evidence sources under `docs/` and Beads.
