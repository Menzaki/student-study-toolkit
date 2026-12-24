import tempfile
import unittest
from pathlib import Path
from student_toolkit.planner import Planner


class PlannerTests(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        self.path = Path(self.tmp.name) / "data" / "planner.json"
        self.planner = Planner(self.path)

    def test_persistence_unicode(self):
        session = self.planner.add("Biochimie – الكيمياء الحيوية", "2027-01-01", 45)
        self.assertEqual(Planner(self.path).list(), [session])

    def test_chronological_list(self):
        self.planner.add("Math", "2027-01-03", 30)
        self.planner.add("English", "2027-01-02", 20)
        self.assertEqual([s.subject for s in self.planner.list()], ["English", "Math"])

    def test_completion_persisted(self):
        session = self.planner.add("Math", "2027-01-01", 60)
        self.planner.complete(session.id)
        self.assertTrue(Planner(self.path).list()[0].completed)

    def test_delete_persisted(self):
        session = self.planner.add("Math", "2027-01-01", 60)
        self.planner.delete(session.id)
        self.assertEqual(Planner(self.path).list(), [])

    def test_invalid_date(self):
        for day in ("2027-02-30", "20270101", "tomorrow"):
            with self.subTest(day=day), self.assertRaises(ValueError):
                self.planner.add("Math", day, 30)

    def test_invalid_duration(self):
        for duration in (0, -1, 1.5, True):
            with self.subTest(duration=duration), self.assertRaises(ValueError):
                self.planner.add("Math", "2027-01-01", duration)

    def test_blank_subject(self):
        with self.assertRaises(ValueError):
            self.planner.add("  ", "2027-01-01", 20)

    def test_missing_id(self):
        with self.assertRaises(ValueError):
            self.planner.complete("missing")
        with self.assertRaises(ValueError):
            self.planner.delete("missing")

    def test_corrupt_file_preserved(self):
        self.path.parent.mkdir()
        self.path.write_text("broken {", encoding="utf-8")
        with self.assertRaises(ValueError):
            Planner(self.path)
        self.assertEqual(self.path.read_text(), "broken {")
