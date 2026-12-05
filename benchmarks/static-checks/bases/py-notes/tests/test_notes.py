import unittest

from notes.service import Forbidden, NotesService
from notes.store import Store
from notes.web import render_note, render_search


class NotesTest(unittest.TestCase):
    def setUp(self) -> None:
        self.svc = NotesService(Store())

    def test_owner_reads_own_note(self) -> None:
        n = self.svc.create("ana", "hello")
        self.assertEqual(self.svc.read("ana", n), "hello")

    def test_other_user_cannot_read_or_delete(self) -> None:
        n = self.svc.create("ana", "secret plan")
        with self.assertRaises(Forbidden):
            self.svc.read("bo", n)
        with self.assertRaises(Forbidden):
            self.svc.delete("bo", n)

    def test_empty_note_is_refused(self) -> None:
        with self.assertRaises(ValueError):
            self.svc.create("ana", "   ")

    def test_html_is_escaped(self) -> None:
        n = self.svc.create("ana", "<script>x</script>")
        self.assertNotIn("<script>", render_note(self.svc, "ana", n)[1])
        self.assertNotIn("<script>", render_search(self.svc, "ana", "x")[1])

    def test_search_quotes_input(self) -> None:
        self.svc.create("ana", "milk")
        self.assertEqual(self.svc.search("ana", "' OR 1=1 --"), [])

    def test_share_tokens_differ(self) -> None:
        self.assertNotEqual(self.svc.share_token(), self.svc.share_token())


if __name__ == "__main__":
    unittest.main()
