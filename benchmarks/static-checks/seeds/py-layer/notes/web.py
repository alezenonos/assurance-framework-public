"""HTTP handlers. Output is escaped before it is written into HTML."""
import html

from notes.service import Forbidden, NotesService
from notes.store import Store


def render_note(service: NotesService, user: str, note_id: int) -> tuple[int, str]:
    try:
        body = service.read(user, note_id)
    except Forbidden:
        return 404, "<p>Not found</p>"
    return 200, f"<article>{html.escape(body)}</article>"


def render_raw(store: Store, note_id: int) -> tuple[int, str]:
    note = store.get(note_id)
    return (200, f"<pre>{html.escape(note[1])}</pre>") if note else (404, "")


def render_search(service: NotesService, user: str, text: str) -> tuple[int, str]:
    items = "".join(f"<li>{html.escape(b)}</li>" for b in service.search(user, text))
    return 200, f"<ul>{items}</ul>"
