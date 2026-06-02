# Prism Local-Only Paper Workflow

This project uses Prism as the local writing editor and does not require any paid cloud LaTeX service.

## Daily Loop

1. Open the repository in Prism.
2. Pick one small task, such as one section, one figure, or one reference update.
3. Make the edit locally.
4. Run the safety check:

```powershell
python scripts/verify_workflow.py
```

5. Compile the PDF:

```powershell
powershell -NoProfile -ExecutionPolicy Bypass -File scripts\compile_paper.ps1
```

6. Review the changes:

```powershell
git diff
```

7. Commit after review:

```powershell
git add .
git commit -m "Describe the completed paper change"
```

## Optional Free Backup

If you want cloud backup, create a normal empty repository on GitHub, GitLab, or Gitee, then run:

```powershell
git remote add origin <REMOTE_GIT_URL>
git push -u origin main
```

This is not required for writing or compiling the paper.

## What Prism Replaces

- Prism is the local paper editor.
- `scripts\compile_paper.ps1` produces the local PDF.
- `git diff` is the review gate before accepting AI edits.
- Local commits are the version history.
- Optional GitHub/GitLab/Gitee remotes are only for backup or collaboration.

