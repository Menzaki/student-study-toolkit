# Contributing

Thank you for considering a contribution to Algerian Student Toolkit.

## Getting started

1. Fork the public repository on GitHub.
2. Clone your fork and create a descriptive branch, e.g. `git checkout -b improve-quiz-feedback`.
3. Make a small, focused change with tests.
4. Run `python -m unittest discover -s tests -v` and `python main.py`.
5. Commit the change and push your branch to your fork.
6. Open a pull request explaining the problem, solution and how you tested it.

## Guidelines

- Keep the core tool usable offline with Python 3.10+.
- Use readable names, clear error messages and the Python standard library where practical.
- Do not add official-looking grade progression rules without verifiable documentation and configurable institutional differences.
- Never upload grades, personal student information or someone else's planner.
- Be respectful and constructive when reporting or reviewing issues.

## Adding quiz questions

Edit `student_toolkit/questions.json`. Every entry needs a topic, prompt, at least two options, a 1-based answer index, and an explanation. Write original questions or use appropriately licensed material; do not copy protected exam banks or textbooks. Check the accuracy of each answer.

Example:
```json
{
  "topic": "Mathematics",
  "prompt": "What is 5 multiplied by 3?",
  "options": ["8", "15", "53"],
  "answer": 2,
  "explanation": "5 multiplied by 3 equals 15."
}
```

By submitting a contribution intended for inclusion, you agree to license it under the project's MIT license.
