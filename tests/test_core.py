import unittest

from editor.core import Document


class TestDocument(unittest.TestCase):
    def test_insert(self):
        d = Document("Привет")
        d.insert(6, ", мир")
        self.assertEqual(d.text, "Привет, мир")
        self.assertTrue(d.modified)

    def test_delete(self):
        d = Document("Привет, мир")
        d.delete(6, 11)
        self.assertEqual(d.text, "Привет")

    def test_undo(self):
        d = Document("abc")
        d.insert(3, "d")
        d.undo()
        self.assertEqual(d.text, "abc")


if __name__ == "__main__":
    unittest.main()
