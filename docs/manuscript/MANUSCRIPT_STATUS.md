# Manuscript Status

- **Project:** bond-from_russia_with_love
- **Manuscript title:** From Russia with Love: LURES — Special-Agent Mission Software
- **Location:** `docs/manuscript/` (canonical source). `output/manuscript/` holds token-resolved copies produced by `scripts/z_generate_manuscript_variables.py`; it is generated, never edited by hand.
- **Type:** Maintained film-package manuscript (9 section files: `00_abstract.md` … `07_scope_and_related_work.md`, `99_references.md`), plus `config.yaml`, `preamble.md`, `references.bib` and the `AGENTS.md` / `SYNTAX.md` sidecars.
- **Status file purpose:** Tracks publication-readiness of the content in this directory. The numbered sections are the maintained source; every metric in them is a `{{TOKEN}}` hydrated from `config.yaml` and `src/from_russia_with_love/manuscript_variables.py`, so no result is hand-authored.
- **Current revision:** `main` at the last verification run (`git rev-parse HEAD`); this file does not pin a SHA, which would go stale on every commit.
- **Publication decision / evidence boundary:** `config.yaml` records `github_repository: docxology/bond-from_russia_with_love` and the journal label `PROJECT BOND — suite of local mission packages` (2026), and its header states the tree is local-only with no DOIs. No DOI is claimed here.
