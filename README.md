# AutoResearch Prism IEEE Paper Workflow

This repository is a local Prism + Git workflow for writing code-oriented academic papers with IEEE LaTeX.

The default workflow is free and local: write in Prism, compile locally, review with Git, and optionally push to GitHub, GitLab, Gitee, or another normal Git remote for backup.

## Current Main Track

**Paper direction:** low-cost evaluation and prompt enhancement for open-source multimodal large language models on medical visual question answering.

The first paper should focus on reproducible application evidence, not on claiming a new foundation model.

## Repository Layout

```text
main.tex                 IEEE paper entry point
refs.bib                 verified bibliography only
sections/                paper sections
figures/                 generated figures
data/                    small local tables and metadata
scripts/                 literature, plotting, and workflow checks
AGENTS.md                Codex operating rules
PAPER_OUTLINE.md         first-paper direction and outline
PAPER_DIRECTIONS.md     first-paper direction choices
```

## Prism Local Workflow

1. Open the repository in Prism and edit one paper section at a time.
2. Keep references in `refs.bib`; do not invent citation keys or entries.
3. Generate figures from scripts and save them under `figures/`.
4. Run:

```powershell
python scripts/verify_workflow.py
```

5. Compile the paper:

```powershell
powershell -NoProfile -ExecutionPolicy Bypass -File scripts\compile_paper.ps1
```

6. Review:

```powershell
git diff
```

7. Commit only after the diff and PDF are correct.

## Optional Free Remote Backup

GitHub, GitLab, Gitee, or another normal Git host can be used as a free remote backup. This is optional. Local Git alone is enough for drafting and version control.

After creating an empty remote repository, add it:

```powershell
git remote add origin <REMOTE_GIT_URL>
git push -u origin main
```

If no remote is configured, keep working locally and commit each reviewed milestone.

## Secondary Track

After the CV multimodal workflow is stable, reuse the same pipeline for search, recommendation, and advertising:

- multimodal product representation for recommendation,
- CTR prediction with image-text enrichment,
- search ranking with visual-language relevance features,
- cold-start recommendation with multimodal representations.
