import subprocess
import sys
import tempfile
import unittest
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]


def run_cli(commands, *args):
    return subprocess.run([sys.executable, str(ROOT / "main.py"), *args],
                          input="\n".join(commands) + "\n", capture_output=True,
                          text=True, encoding="utf-8", cwd=ROOT, timeout=5, check=True).stdout


class CLITests(unittest.TestCase):
    def test_grade_flow(self):
        output = run_cli(["1", "Biochemistry", "3", "f", "14", "Math", "2", "f", "10", "", "0"])
        self.assertIn("12.40/20", output)

    def test_planner_flow(self):
        with tempfile.TemporaryDirectory() as directory:
            path = str(Path(directory) / "planner.json")
            args = ("--planner-file", path)
            add = run_cli(["2", "1", "Math", "2027-01-01", "30", "0", "0"], *args)
            self.assertIn("Session saved", add)
            status = run_cli(["2", "3", "1", "2", "0", "0"], *args)
            self.assertIn("done", status)
            self.assertIn("Pending revision: 0 minutes", status)

    def test_quiz_flow(self):
        output = run_cli(["3", "1", "1", "2", "2", "2", "0"])
        self.assertIn("Final score: 4/4", output)
