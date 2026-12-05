import json
import re
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parents[1] / "problems"
SLUGS = sorted(p.name for p in ROOT.iterdir() if p.is_dir())
SECTIONS = ["## 1. Problem", "## 2. Reference solution", "## 3. Grading rubric",
            "## 4. Model response under review", "## 5. Evaluation"]


def test_ten_problems():
    assert len(SLUGS) == 10


@pytest.mark.parametrize("slug", SLUGS)
def test_files_and_sections(slug):
    d = ROOT / slug
    for name in ("README.md", "solution.tex", "answer.json"):
        assert (d / name).is_file()
    text = (d / "README.md").read_text()
    for s in SECTIONS:
        assert s in text


@pytest.mark.parametrize("slug", SLUGS)
def test_rubric_totals_ten_and_score_consistent(slug):
    text = (ROOT / slug / "README.md").read_text()
    rubric = text.split("## 3. Grading rubric")[1].split("## 4.")[0]
    points = [int(m) for m in re.findall(r"^\| \d+ \| .+ \| (\d+) \|$", rubric, re.MULTILINE)]
    assert sum(points) == 10
    evaluation = text.split("## 5. Evaluation")[1]
    awarded = re.findall(r"^\| \d+ \| .+ \| (\d+) / (\d+) \|$", evaluation, re.MULTILINE)
    assert [int(b) for _, b in awarded] == points
    total = sum(int(a) for a, _ in awarded)
    assert f"**Score: {total} / 10**" in evaluation
    assert json.loads((ROOT / slug / "answer.json").read_text())["score"] == total


@pytest.mark.parametrize("slug", SLUGS)
def test_latex_is_balanced(slug):
    tex = (ROOT / slug / "solution.tex").read_text()
    assert tex.count("\\begin{") == tex.count("\\end{")
    assert tex.count("{") == tex.count("}")
