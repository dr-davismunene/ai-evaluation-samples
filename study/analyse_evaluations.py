"""Summary statistics for the ten evaluations, as reported in the accompanying paper.

    python study/analyse_evaluations.py

Reads each sample's evaluation table and error tags, and prints the score, the
first criterion not awarded, and the frequency of each error tag.
"""

from __future__ import annotations

import collections
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def parse(readme: Path):
    evaluation = readme.read_text().split("## 5. Evaluation")[1]
    criteria = [
        (name, int(awarded), int(points))
        for _, name, awarded, points in re.findall(
            r"^\| (\d+) \| (.*?) \| (\d+) / (\d+) \|", evaluation, re.MULTILINE
        )
    ]
    tags = re.findall(r"^\| `([A-Z-]+)` \|", evaluation, re.MULTILINE)
    return criteria, tags


def main():
    tag_counts = collections.Counter()
    all_criteria = []
    scores = []
    for readme in sorted((ROOT / "problems").glob("*/README.md")):
        criteria, tags = parse(readme)
        score = sum(a for _, a, _ in criteria)
        first = next((i + 1 for i, (_, a, p) in enumerate(criteria) if a < p), None)
        print(
            f"{readme.parent.name:34s} score {score:2d}/10  first lost {first} of {len(criteria)}  tags {', '.join(tags)}"
        )
        tag_counts.update(tags)
        all_criteria += criteria
        scores.append(score)
    full = sum(a == p for _, a, p in all_criteria)
    print(
        f"\nmean score {sum(scores) / len(scores):.1f}; criteria {len(all_criteria)}, awarded in full {full}"
    )
    print(f"tags assigned {sum(tag_counts.values())}, distinct {len(tag_counts)}")
    for tag, count in tag_counts.most_common():
        print(f"  {tag:24s} {count}")


if __name__ == "__main__":
    main()
