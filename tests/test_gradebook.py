from pathlib import Path
from unittest.mock import Mock, patch
import pytest
import requests

from gradebook import Recordformaterror, ScorerangeError, Traineerec, fetch, load, parse_line, save


@pytest.mark.parametrize("line", ["", "Alice", "Alice,bad", ",90"])
def test_parse_bad_lines(line: str) -> None:
    with pytest.raises(Recordformaterror):
        parse_line(line)


def test_parse_valid_line() -> None:
    rec = parse_line("Alice,92,python")
    assert rec.name == "Alice"
    assert rec.score == 92
    assert rec.grade == "A"


@pytest.mark.parametrize("score,grade", [(90, "A"), (80, "B"), (70, "C"), (60, "D"), (59, "F")])
def test_grade_boundaries(score: int, grade: str) -> None:
    assert Traineerec("Test", score).grade == grade


def test_score_out_of_range() -> None:
    with pytest.raises(ScorerangeError) as err:
        Traineerec("Eve", 150)
    assert err.value.payload == 150


def test_save_and_load(tmp_path: Path) -> None:
    path = str(tmp_path / "state.json")
    records = [Traineerec("Alice", 95)]
    save(records, path)
    assert load(path) == records


@patch("gradebook.services.requests.get")
def test_fetch_ok(mock_get: Mock) -> None:
    mock_get.return_value.json.return_value = {"id": 1}
    assert fetch(1) == {"id": 1}


@patch("gradebook.services.requests.get", side_effect=requests.Timeout)
def test_fetch_timeout(mock_get: Mock) -> None:
    assert fetch(1) is None


@patch("gradebook.services.requests.get", side_effect=requests.ConnectionError)
def test_fetch_connection_error(mock_get: Mock) -> None:
    assert fetch(1) is None