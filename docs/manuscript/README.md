# docs/manuscript/ — LURES (From Russia with Love, 1963)

Mission codename **LURES**. Numbered sections use `{{TOKEN}}` placeholders
hydrated from `src/from_russia_with_love/manuscript_variables.py` (see
`AGENTS.md` for the token protocol). Figures live under `output/figures/`
after running `scripts/z_generate_manuscript_variables.py`.

## Sections

| File | Section |
| --- | --- |
| `00_abstract.md` | Abstract |
| `01_introduction.md` | Introduction |
| `02_methodology.md` | Methodology |
| `03_results.md` | Results |
| `04_conclusion.md` | Conclusion |
| `05_experimental_setup.md` | Experimental setup |
| `06_reproducibility.md` | Reproducibility |
| `07_scope_and_related_work.md` | Scope and related work |
| `99_references.md` | References |

`output/manuscript/` is the generated, token-resolved copy of these sections —
output, not maintained source.

## Render

Prerequisites: Python 3.11+ with `uv`; Pandoc 3.x and XeLaTeX for the PDF.

```bash
uv run python scripts/z_generate_manuscript_variables.py
```

Writes `output/data/manuscript_variables.json` and the token-resolved sections
to `output/manuscript/`; figures land in `output/figures/`. Build the PDF from
`output/manuscript/` with Pandoc.
