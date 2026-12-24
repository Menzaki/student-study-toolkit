"""Weighted grade calculations on a 0–20 scale."""
from dataclasses import dataclass
from math import isfinite, fsum


def _number(value, label, minimum, maximum=None):
    try:
        value = float(value)
    except (ValueError, TypeError) as exc:
        raise ValueError(f"{label} must be a number.") from exc
    if not isfinite(value) or value < minimum or (maximum is not None and value > maximum):
        bounds = f"{minimum}–{maximum}" if maximum is not None else f"at least {minimum}"
        raise ValueError(f"{label} must be finite and {bounds}.")
    return value


@dataclass(frozen=True)
class Module:
    name: str
    grade: float
    coefficient: float = 1

    def __post_init__(self):
        if not isinstance(self.name, str) or not self.name.strip():
            raise ValueError("Module name is required.")
        object.__setattr__(self, "grade", _number(self.grade, "Grade", 0, 20))
        coefficient = _number(self.coefficient, "Coefficient", 0)
        if coefficient == 0:
            raise ValueError("Coefficient must be positive.")
        object.__setattr__(self, "coefficient", coefficient)


def module_grade(exam, coursework, exam_weight=60):
    """Calculate a module grade using a configurable exam percentage."""
    exam = _number(exam, "Exam grade", 0, 20)
    coursework = _number(coursework, "Coursework grade", 0, 20)
    weight = _number(exam_weight, "Exam weight (%)", 0, 100) / 100
    return exam * weight + coursework * (1 - weight)


def weighted_average(modules):
    """Calculate the coefficient-weighted average without intermediate rounding."""
    modules = list(modules)
    if not modules:
        raise ValueError("Enter at least one module.")
    scale = max(m.coefficient for m in modules)
    weights = [m.coefficient / scale for m in modules]
    return fsum(m.grade * w for m, w in zip(modules, weights)) / fsum(weights)
