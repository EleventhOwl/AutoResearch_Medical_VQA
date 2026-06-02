from __future__ import annotations

import re
import sys
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]

REQUIRED_PATHS = [
    "AGENTS.md",
    "README.md",
    "main.tex",
    "refs.bib",
    "sections/introduction.tex",
    "sections/related_work.tex",
    "sections/method.tex",
    "sections/experiments.tex",
    "sections/discussion.tex",
    "sections/conclusion.tex",
    "PAPER_OUTLINE.md",
    "data/paper_plan.json",
    "scripts/fetch_literature.py",
    "scripts/make_example_figure.py",
]


def read(path: str) -> str:
    return (ROOT / path).read_text(encoding="utf-8")


def fail(message: str) -> None:
    print(f"FAIL: {message}")
    sys.exit(1)


def check_required_files() -> None:
    missing = [path for path in REQUIRED_PATHS if not (ROOT / path).exists()]
    if missing:
        fail("Missing required files: " + ", ".join(missing))


def check_main_inputs() -> None:
    main = read("main.tex")
    expected_inputs = [
        "sections/introduction",
        "sections/related_work",
        "sections/method",
        "sections/experiments",
        "sections/discussion",
        "sections/conclusion",
    ]
    for section in expected_inputs:
        if f"\\input{{{section}}}" not in main:
            fail(f"main.tex does not include {section}")
    if "\\bibliography{refs}" not in main:
        fail("main.tex does not use refs.bib")


def check_citation_keys() -> None:
    bib = read("refs.bib")
    keys = set(re.findall(r"@\w+\{([^,\s]+)", bib))
    if not keys:
        fail("refs.bib has no bibliography entries")

    cited = set()
    for tex_path in (ROOT / "sections").glob("*.tex"):
        text = tex_path.read_text(encoding="utf-8")
        for match in re.findall(r"\\cite\{([^}]+)\}", text):
            cited.update(key.strip() for key in match.split(","))

    missing = sorted(cited - keys)
    if missing:
        fail("Citation keys missing from refs.bib: " + ", ".join(missing))

    for entry in bib.split("@"):
        if not entry.strip():
            continue
        has_trace = any(field in entry for field in ["doi =", "url =", "eprint ="])
        if not has_trace:
            fail("A bibliography entry lacks DOI, URL, or eprint traceability")


def check_no_fake_result_markers() -> None:
    experiments = read("sections/experiments.tex")
    forbidden_patterns = [
        r"state[- ]of[- ]the[- ]art",
        r"SOTA",
        r"outperform[s]?\s+all",
    ]
    for pattern in forbidden_patterns:
        if re.search(pattern, experiments, flags=re.IGNORECASE):
            fail(f"Unsafe unverified result claim found: {pattern}")


def check_no_paid_cloud_editor_mentions() -> None:
    banned_word = "over" + "leaf"
    ignored = {ROOT / "build", ROOT / ".git"}
    for path in ROOT.rglob("*"):
        if any(parent in path.parents for parent in ignored):
            continue
        if not path.is_file():
            continue
        if path.name == "literature_candidates.json":
            continue
        text = path.read_text(encoding="utf-8", errors="ignore")
        if re.search(banned_word, text, flags=re.IGNORECASE):
            fail(f"Removed cloud editor mention remains in {path.relative_to(ROOT)}")


def main() -> None:
    check_required_files()
    check_main_inputs()
    check_citation_keys()
    check_no_fake_result_markers()
    check_no_paid_cloud_editor_mentions()
    print("PASS: workflow structure, citations, and safety checks look valid.")


if __name__ == "__main__":
    main()
