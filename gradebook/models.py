from dataclasses import dataclass, field
from typing import Any
from gradebook.errors import ScorerangeError


def compute_grade(score: int) -> str:
    if score >= 90:
        return "A"
    if score >= 80:
        return "B"
    if score >= 70:
        return "C"
    if score >= 60:
        return "D"
    return "F"


@dataclass
class Traineerec:
    name: str
    score: int
    tags: list[str] = field(default_factory=list)
    grade: str = field(init=False)

    def __post_init__(self) -> None:
        if not 0 <= self.score <= 100:
            raise ScorerangeError(
                f"score must be 0-100, got {self.score}",
                payload=self.score,
            )
        self.grade = compute_grade(self.score)

    def to_dict(self) -> dict[str, Any]:
        return {
            "name": self.name,
            "score": self.score,
            "tags": self.tags,
        }

    @classmethod
    def from_dict(cls, data: dict[str, Any]) -> "Traineerec":
        return cls(
            name=str(data["name"]),
            score=int(data["score"]),
            tags=list(data.get("tags", [])),
        )

    def __str__(self) -> str:
        return f"{self.name}: {self.score} ({self.grade})"