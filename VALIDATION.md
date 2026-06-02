# Validation Notes

Last checked: 2026-06-02

## Passed

- Repository structure exists for the Prism + Git + IEEE LaTeX workflow.
- Repository documentation uses Prism as the default local writing editor.
- `python scripts/verify_workflow.py` passed.
- `python scripts/make_example_figure.py` generated `figures/workflow_workload_plan.svg`.
- `python scripts/fetch_literature.py "medical visual question answering multimodal large language model" --limit 2` wrote candidate literature output and handled source failures without crashing.
- Forced Tectonic compilation produced `build/main.pdf`.
- In-app browser visual inspection of the local PDF was blocked by the browser security policy for local file URLs.
- Git was initialized locally.

## Local Notes

- Full TeX Live tools are not installed locally.
- The bundled Tectonic executable works after its required packages are available, and `scripts/compile_paper.ps1` uses that route.
- The LaTeX plugin's automatic mode is conservative for bibliography projects and may skip Tectonic unless `--compiler tectonic` is specified.
- The current PDF is a draft scaffold. It intentionally contains placeholder result cells and must not be treated as an experimental paper yet.

## Next Action

Use this local loop for the next writing iteration:

1. Edit in Prism.
2. Fill real experiment results only after running the planned evaluations.
3. Run the safety check and local PDF compile.
4. Optionally add a normal free Git remote such as GitHub, GitLab, or Gitee for backup.
5. Install or enable TeX Live locally if the final journal template needs tools beyond Tectonic.

