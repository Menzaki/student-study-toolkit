# Algerian Student Toolkit

A small, free, offline Python toolkit for students in Algeria. It helps with three everyday study tasks: calculating grades out of 20, planning revision sessions, and practising short quizzes with feedback.

**Status:** v0.1.0 — initial implementation. No usage or adoption metrics are claimed.

## Features

- **Grade calculator:** calculate module grades with your own exam/coursework weight and coefficient-weighted semester averages. Accepts decimal grades.
- **Revision planner:** add dated study sessions, view them in date order, mark them complete, delete them, and calculate pending study minutes. Sessions are saved locally between runs.
- **Practice quizzes:** 12 original questions covering mathematics, biochemistry and study skills, with immediate feedback, explanations and scores.
- Works offline with the Python standard library; no accounts or paid services required.

## Requirements

Python 3.10 or newer. No packages to install.

## Run

Download and extract the source, or clone the public repository after it has been published:

```bash
git clone https://github.com/Menzaki/student-study-toolkit.git
cd student-study-toolkit
python main.py
```

On Windows, use `py main.py` instead if the `python` command is not available. You can also use `python -m student_toolkit`.

At the menu, choose `1` for grades, `2` for revision planning, `3` for quizzes, or `0` to exit.

### Grade calculations

Example: Biochemistry has grade 14/20 and coefficient 3; Mathematics has grade 10/20 and coefficient 2. The weighted average is (14 × 3 + 10 × 2) / (3 + 2) = **12.40/20**.

For a module with exam grade 15, coursework grade 12 and an exam weight of 60%, the result is 13.80/20. Enter your own exam weight; the example is not a universal Algerian grading rule. The toolkit does not decide official pass/fail, credits, compensation or progression. Check your department's regulations.

### Revision planner and privacy

Study sessions are saved at `~/.student-study-toolkit/planner.json` by default. You can choose another file:

```bash
python main.py --planner-file my-private-plan.json
```

No data is sent online by the program. Keep your personal planner files outside the repository or add them to your local Git ignore rules. Do not commit real student records. If a planner file becomes corrupted, back it up and repair or rename it before using the planner again. Use only one writer at a time.

### Quizzes

Choose a topic or all questions. Enter the number of your answer; the program displays feedback and an explanation. Press q to stop. The initial questions are introductory practice, not an official curriculum or a complete exam bank.

## Run tests

From the project directory:

```bash
python -m unittest discover -s tests -v
```

## Project structure

```text
main.py
student_toolkit/
  __main__.py       Interactive CLI
  grades.py         Grade calculations
  planner.py        Local revision planner
  quiz.py           Question validation and scoring
  questions.json    Editable practice questions
tests/              Automated tests
CONTRIBUTING.md
LICENSE
```

## Roadmap

Possible future development, not implemented yet:
- Arabic and French interface translations.
- More subject-specific question banks reviewed by contributors.
- Import and export tools for grade records and study schedules.
- Optional accessible graphical interface.

## Contributing

Bug reports, tests, translations and new original questions are welcome. Read [CONTRIBUTING.md](CONTRIBUTING.md).

## License

[MIT](LICENSE).
