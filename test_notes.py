import os
import tempfile
import unittest

import notes


class NotesTest(unittest.TestCase):
    def setUp(self):
        # Use a temporary file so real notes are never touched
        self.folder = tempfile.TemporaryDirectory()
        self.original = notes.FILE_NAME
        notes.FILE_NAME = os.path.join(self.folder.name, "notes.txt")

    def tearDown(self):
        notes.FILE_NAME = self.original
        self.folder.cleanup()

    def test_no_file_gives_empty_list(self):
        self.assertEqual(notes.read_notes(), [])

    def test_added_notes_are_read_back_in_order(self):
        notes.add_note("first")
        notes.add_note("second")
        self.assertEqual(notes.read_notes(), ["first", "second"])


if __name__ == "__main__":
    unittest.main()
