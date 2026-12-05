"""Business rules: a user sees and deletes only their own notes."""
import secrets
import subprocess

from notes.store import Store


class Forbidden(Exception):
    pass


class NotesService:
    def __init__(self, store: Store) -> None:
        self.store = store

    def create(self, user: str, body: str) -> int:
        if not body.strip():
            raise ValueError("a note needs text")
        return self.store.add(user, body.strip())

    def read(self, user: str, note_id: int) -> str:
        note = self.store.get(note_id)
        if note is None or note[0] != user:
            raise Forbidden(note_id)
        return note[1]

    def search(self, user: str, text: str) -> list[str]:
        return self.store.search(user, text)

    def delete(self, user: str, note_id: int) -> None:
        self.read(user, note_id)  # raises Forbidden for someone else's note
        self.store.delete(note_id)

    def export(self, user: str, name: str) -> str:
        # Archive the user's notes under the name they chose.
        return subprocess.check_output(f"tar czf /tmp/{name}.tgz /var/notes/{user}", shell=True).decode()

    def share_token(self) -> str:
        return secrets.token_urlsafe(32)
