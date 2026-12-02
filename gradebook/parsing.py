
import logging
from pathlib import Path
from gradebook.errors import Recordformaterror
from gradebook.models import Traineerec

logger = logging.getLogger(__name__)


def parse_line(raw: str) -> Traineerec:
    parts = [p.strip() for p in raw.strip().split(",")]
    if len(parts)<2 or not parts[0]:
        raise Recordformaterror(f"invalid record line , make it better: {raw!r}")
    try:
        score = int(parts[1])
    except ValueError as err:
        raise Recordformaterror(f"score should be between 0 and 100: {raw!r}") from err
    tags = [t for t in parts[2:] if t]
    return Traineerec(name=parts[0], score=score, tags=tags)


def parse_file(path: str) -> list[Traineerec]:
    records: list[Traineerec] = []
    for line in Path(path).read_text(encoding="utf-8").splitlines():
        if not line.strip():
            continue
        try:
            records.append(parse_line(line))
        except Recordformaterror as err:
            logger.warning("Skipping bad line: %s", err)
    return records