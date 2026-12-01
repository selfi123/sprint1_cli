import json
from pathlib import Path
from gradebook.models import Traineerec


def save(records, path) -> None:
    data = [r.to_dict() for r in records]
    Path(path).write_text(json.dumps(data, indent=2), encoding="utf-8")


def load(path):
    file_path = Path(path)
    if not file_path.exists():
        return []
    raw = json.loads(file_path.read_text(encoding="utf-8"))
    return [Traineerec.from_dict(item) for item in raw]