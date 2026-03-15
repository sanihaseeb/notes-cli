import json
from pathlib import Path
from datetime import datetime

NOTES_DIR = Path.home() / ".notes-cli"
NOTES_FILE = NOTES_DIR / "notes.json"


def _load() -> list[dict]:
    if not NOTES_FILE.exists():
        return []
    return json.loads(NOTES_FILE.read_text())


def _save(notes: list[dict]) -> None:
    NOTES_DIR.mkdir(exist_ok=True)
    NOTES_FILE.write_text(json.dumps(notes, indent=2))


def add_note(content: str) -> dict:
    notes = _load()
    note = {
        "id": len(notes) + 1,
        "content": content,
        "created_at": datetime.now().isoformat(),
    }
    notes.append(note)
    _save(notes)
    return note


def get_notes() -> list[dict]:
    return _load()


def edit_note(note_id: int, new_content: str) -> bool:
    notes = _load()
    for note in notes:
        if note["id"] == note_id:
            note["content"] = new_content
            _save(notes)
            return True
    return False


def search_notes(query: str) -> list[dict]:
    notes = _load()
    q = query.lower()
    return [n for n in notes if q in n["content"].lower()]


def delete_note(note_id: int) -> bool:
    notes = _load()
    filtered = [n for n in notes if n["id"] != note_id]
    if len(filtered) == len(notes):
        return False
    _save(filtered)
    return True
