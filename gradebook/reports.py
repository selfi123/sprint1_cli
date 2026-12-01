from collections import Counter
from typing import Any
from gradebook.models import Traineerec


def list_records(
    records: list[Traineerec],
    passing_only: bool = False,
) -> list[Traineerec]:
    filtered=[r for r in records if not passing_only or r.score>=60]
    return sorted(filtered,key=lambda r: r.score, reverse=True)


def calculating(records: list[Traineerec]) -> dict[str, Any]:
    if not records:
        return {"count":0,"mean":0.0,"min":0,"max":0,"grades":{}}
    scores = [r.score for r in records]
    grades = dict(Counter(r.grade for r in records))
    return {
        "count":len(records),
        "mean":round(sum(scores)/len(scores),2),
        "min":min(scores),
        "max":max(scores),
        "grades":grades,
    }