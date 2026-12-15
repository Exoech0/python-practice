"""Перевірки журналу без зміни робочих даних."""
import os
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest

from src.records import make_record, parse_record
from src.storage import load, save


class JournalTests(unittest.TestCase):
    def setUp(self):
        folder = tempfile.TemporaryDirectory()
        self.addCleanup(folder.cleanup)
        self.path = Path(folder.name) / "records.json"

    def session(self, data):
        result = subprocess.run(
            [sys.executable, "-B", str(Path(__file__).with_name("main.py").resolve())],
            cwd=self.path.parent, input=data, encoding="utf-8", capture_output=True,
            env=dict(os.environ, PYTHONUTF8="1"), timeout=5, check=True
        )
        return result.stdout

    def test_limits(self):
        for score in (0, 100):
            self.assertEqual(parse_record(" Фізика ", str(score)),
                             {"subject": "Фізика", "score": score})

    def test_invalid_records(self):
        for text in ("-1", "101", "abc", "2.5", ""):
            self.assertRaises(ValueError, parse_record, "Фізика", text)
        self.assertRaises(ValueError, make_record, "  ", 75)
        self.assertRaises(ValueError, make_record, "Фізика", True)

    def test_storage(self):
        self.assertEqual(load(self.path), [])
        records = [make_record("Механіка", 90)]
        save(records, self.path)
        self.assertIn("Механіка", self.path.read_text(encoding="utf-8"))
        self.assertEqual(load(self.path), records)
        self.assertFalse(self.path.with_suffix(".tmp").exists())

    def test_corrupt_file(self):
        for data in ("{", "{}", "[null]", '[{"subject":"A","score":101}]'):
            self.path.write_text(data, encoding="utf-8")
            self.assertIn("Не вдалося прочитати", self.session("0\n"))
            self.assertEqual(self.path.read_text(encoding="utf-8"), data)

    def test_menu_and_restart(self):
        first = self.session("2\n9\n1\nФізика\nabc\n1\nФізика\n80\n1\nАлгебра\n95\n0\n")
        self.assertIn("Журнал порожній", first)
        self.assertIn("Оберіть 0", first)
        self.assertIn("Помилка:", first)
        self.assertEqual(first.count("Оцінку збережено"), 2)
        second = self.session("2\n0\n")
        self.assertIn("Записів: 2. Середня: 87.50", second)
        self.assertIn("Мінімум: 80. Максимум: 95.", second)


if __name__ == "__main__":
    unittest.main(verbosity=2)
