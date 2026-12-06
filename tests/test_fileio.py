import os
import tempfile
import unittest

from editor.fileio import open_file, save_file


class TestFileIO(unittest.TestCase):
    def test_save_and_open(self):
        path = os.path.join(tempfile.mkdtemp(), "a.txt")
        save_file(path, "Привет, мир")
        self.assertEqual(open_file(path), "Привет, мир")


if __name__ == "__main__":
    unittest.main()
