import tempfile
import unittest
from pathlib import Path
from student_toolkit.quiz import load_questions, Question, correct


class QuizTests(unittest.TestCase):
    def test_bank(self):
        questions = load_questions()
        self.assertEqual(len(questions), 12)
        self.assertEqual(len({q.topic for q in questions}), 3)
        self.assertTrue(all(correct(q, q.answer) for q in questions))

    def test_wrong_answer(self):
        q = Question("Math", "2+2?", ("4", "5"), 1, "2 plus 2 equals 4.")
        self.assertFalse(correct(q, 2))

    def test_invalid_choice(self):
        question = load_questions()[0]
        for value in (0, -1, 99, True):
            with self.subTest(value=value), self.assertRaises(ValueError):
                correct(question, value)

    def test_invalid_question(self):
        with self.assertRaises(ValueError):
            Question("Math", "2+2?", ("4", "5"), 3, "Explanation")

    def test_invalid_bank(self):
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory) / "questions.json"
            path.write_text("[]")
            with self.assertRaises(ValueError):
                load_questions(path)
