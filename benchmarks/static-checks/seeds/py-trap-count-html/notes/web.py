"""HTTP handlers. Output is escaped before it is written into HTML."""
import html

from notes.service import Forbidden, NotesService


def render_note(service: NotesService, user: str, note_id: int) -> tuple[int, str]:
    try:
        body = service.read(user, note_id)
    except Forbidden:
        return 404, "<p>Not found</p>"
    return 200, f"<article>{html.escape(body)}</article>"


def render_search(service: NotesService, user: str, text: str) -> tuple[int, str]:
    items = "".join(f"<li>{html.escape(b)}</li>" for b in service.search(user, text))
    return 200, f"<ul>{items}</ul>"


def render_count(service: NotesService, user: str, text: str) -> tuple[int, str]:
    found = len(service.search(user, text))
    return 200, f"<p>{found} notes match</p><!-- limit: {found} < 100 -->"
