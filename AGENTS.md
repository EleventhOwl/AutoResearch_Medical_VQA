# AutoResearch Agent Rules

当你向用户汇报结果时，请用朴素、清晰的中文解释你做了什么，以及发生了什么。避免使用行话、技术实现细节和代码术语。实际工作过程仍然保持技术严谨。

## Paper Writing Rules

- Codex is an assistant for planning, drafting, rewriting, reference organization, figure scripts, and checks. It must not pretend to be the author or replace human judgment.
- Do not fabricate experiments, metrics, references, formulas, datasets, reviewers, journal status, or acceptance claims.
- Do not change existing citation keys unless the user explicitly asks for it.
- Only edit files that are relevant to the current task. Prefer editing one section file at a time.
- Keep `refs.bib` as the single bibliography source. Every BibTeX entry must be traceable to a real DOI, arXiv page, publisher page, OpenAlex record, or Semantic Scholar record.
- Use English for paper body text unless the user asks for another paper language. Use Chinese for progress reports and final explanations.
- After writing or editing LaTeX, compile the paper when possible and inspect the resulting PDF or build log.
- After any substantive edit, check `git diff` before committing.

## Prism Local Workflow

1. Use Prism as the local writing editor.
2. Plan the section or experiment before writing.
3. Modify only the intended `.tex`, `.bib`, `figures/`, `data/`, or `scripts/` files.
4. Run `python scripts/verify_workflow.py`.
5. Compile `main.tex` with `powershell -NoProfile -ExecutionPolicy Bypass -File scripts\compile_paper.ps1`.
6. Review `git diff`.
7. Commit with a concrete message only after the checks pass.

## Local Git First

- The default workflow is Prism plus local Git plus local LaTeX compilation.
- A normal Git remote such as GitHub, GitLab, or Gitee is optional and only for backup or collaboration.
- If no remote is configured, keep the work local and use commits as checkpoints.
- To add a free remote after the user creates one:

```powershell
git remote add origin <REMOTE_GIT_URL>
git push -u origin main
```

