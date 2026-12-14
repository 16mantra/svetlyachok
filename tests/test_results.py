"""Тесты сохранения результатов."""

import json
import os
import tempfile
import unittest

from game.results import best_score, load_results, save_result


class TestResults(unittest.TestCase):
    def setUp(self):
        self.folder = tempfile.TemporaryDirectory()
        self.path = os.path.join(self.folder.name, "results.json")

    def tearDown(self):
        self.folder.cleanup()

    def test_save_appends(self):
        save_result({"score": 1}, self.path)
        save_result({"score": 2}, self.path)
        with open(self.path, encoding="utf-8") as file:
            self.assertEqual(json.load(file), [{"score": 1}, {"score": 2}])

    def test_creates_folder(self):
        path = os.path.join(self.folder.name, "new", "results.json")
        save_result({"score": 1}, path)
        self.assertTrue(os.path.exists(path))

    def test_load_missing_file(self):
        self.assertEqual(load_results(self.path), [])

    def test_load_broken_file(self):
        with open(self.path, "w", encoding="utf-8") as file:
            file.write("{не json")
        self.assertEqual(load_results(self.path), [])

    def test_keeps_cyrillic(self):
        save_result({"player": "Арсен"}, self.path)
        with open(self.path, encoding="utf-8") as file:
            self.assertIn("Арсен", file.read())

    def test_best_score_of_player(self):
        save_result({"player": "Арсен", "score": 50}, self.path)
        save_result({"player": "Арсен", "score": 120}, self.path)
        save_result({"player": "Женя", "score": 300}, self.path)
        self.assertEqual(best_score(self.path, "Арсен"), 120)

    def test_best_score_new_player(self):
        self.assertEqual(best_score(self.path, "Новичок"), 0)


if __name__ == "__main__":
    unittest.main()
