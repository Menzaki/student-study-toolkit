"""Small editable practice quizzes; no network or third-party dependencies."""
from dataclasses import dataclass
import json
from pathlib import Path


@dataclass(frozen=True)
class Question:
    topic: str
    prompt: str
    options: tuple[str, ...]
    answer: int
    explanation: str

    def __post_init__(self):
        if not all(isinstance(v, str) and v.strip() for v in (self.topic, self.prompt, self.explanation)):
            raise ValueError("Each question requires a topic, prompt and explanation.")
        if len(self.options) < 2 or not all(isinstance(v, str) and v.strip() for v in self.options):
            raise ValueError("Each question needs at least two non-empty options.")
        if type(self.answer) is not int or not 1 <= self.answer <= len(self.options):
            raise ValueError("Answer must be a valid 1-based option number.")


def load_questions(path=None):
    path = Path(path) if path is not None else Path(__file__).with_name("questions.json")
    with path.open(encoding="utf-8") as handle:
        records = json.load(handle)
    if not isinstance(records, list) or not records:
        raise ValueError("Question bank must be a non-empty list.")
    questions = []
    for record in records:
        try:
            if not isinstance(record["options"], list):
                raise ValueError("Options must be a list.")
            questions.append(Question(**{**record, "options": tuple(record["options"])}))
        except (TypeError, KeyError) as exc:
            raise ValueError("Invalid question record.") from exc
    return questions


def correct(question, choice):
    if type(choice) is not int or not 1 <= choice <= len(question.options):
        raise ValueError("Choose one of the numbered options.")
    return choice == question.answer
