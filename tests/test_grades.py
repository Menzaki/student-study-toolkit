import unittest
from student_toolkit.grades import Module, module_grade, weighted_average


class GradeTests(unittest.TestCase):
    def test_weighted_average(self):
        self.assertAlmostEqual(weighted_average([Module("Biochemistry", 14, 3), Module("Math", 10, 2)]), 12.4)

    def test_exam_coursework(self):
        self.assertAlmostEqual(module_grade(15, 12, 60), 13.8)

    def test_weight_boundaries(self):
        self.assertEqual(module_grade(15, 12, 0), 12)
        self.assertEqual(module_grade(15, 12, 100), 15)

    def test_grade_boundaries(self):
        self.assertEqual(weighted_average([Module("A", 0), Module("B", 20)]), 10)

    def test_invalid_grades(self):
        for value in (-1, 21, float("nan"), float("inf"), "abc"):
            with self.subTest(value=value), self.assertRaises(ValueError):
                Module("A", value)

    def test_invalid_coefficient(self):
        for value in (0, -1, float("inf")):
            with self.subTest(value=value), self.assertRaises(ValueError):
                Module("A", 10, value)

    def test_invalid_weight(self):
        with self.assertRaises(ValueError):
            module_grade(12, 13, 101)

    def test_empty_list(self):
        with self.assertRaises(ValueError):
            weighted_average([])

    def test_empty_name(self):
        with self.assertRaises(ValueError):
            Module(" ", 10)
