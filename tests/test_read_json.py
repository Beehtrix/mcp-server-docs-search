import json
from pathlib import Path

from docs_search.cli import main


def _doc(tmp_path: Path) -> Path:
    (tmp_path / "guide.md").write_text(
        "# Guide\n\nIntro text.\n\n## Install\n\nRun it now.\n", encoding="utf-8"
    )
    return tmp_path


def test_read_format_json_whole_doc(tmp_path: Path, capsys) -> None:
    root = _doc(tmp_path)

    assert main(["read", "guide.md", "--root", str(root), "--format", "json"]) == 0
    data = json.loads(capsys.readouterr().out)
    assert data["path"] == "guide.md"
    assert data["heading"] is None
    assert data["start_line"] == 1
    assert data["end_line"] == 7
    assert "Intro text." in data["text"]


def test_read_format_json_section(tmp_path: Path, capsys) -> None:
    root = _doc(tmp_path)

    assert main(["read", "guide.md", "--heading", "Install", "--root", str(root), "--format", "json"]) == 0
    data = json.loads(capsys.readouterr().out)
    assert data["heading"] == "Guide > Install"
    assert data["start_line"] == 5
    assert data["end_line"] == 7
    assert "Run it now." in data["text"]
