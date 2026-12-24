"""Interactive terminal interface. Run with python -m student_toolkit."""
import argparse
from pathlib import Path
from .grades import Module, module_grade, weighted_average
from .planner import Planner
from .quiz import load_questions, correct


def ask_number(prompt):
    return float(input(prompt).strip().replace(",", "."))


def grade_menu():
    modules = []
    while True:
        name = input("Module name (blank to calculate): ").strip()
        if not name:
            break
        try:
            coefficient = ask_number("Coefficient: ")
            mode = input("Enter final grade (F) or exam/coursework (E)? ").strip().lower()
            if mode == "e":
                exam = ask_number("Exam /20: ")
                coursework = ask_number("Coursework /20: ")
                weight = ask_number("Exam weight (%) — check your course rules: ")
                grade = module_grade(exam, coursework, weight)
            elif mode == "f":
                grade = ask_number("Final module grade /20: ")
            else:
                raise ValueError("Choose F or E.")
            modules.append(Module(name, grade, coefficient))
            print(f"Added {name}: {grade:.2f}/20")
        except ValueError as exc:
            print(f"Could not add module: {exc}")
    if modules:
        print(f"Weighted average: {weighted_average(modules):.2f}/20")
        print("Informational only; official progression and compensation rules may differ.")
    else:
        print("No modules entered.")


def planner_menu(path):
    planner = Planner(path)
    while True:
        print("\nRevision planner: 1 Add | 2 List | 3 Complete | 4 Delete | 0 Back")
        choice = input("> ").strip()
        try:
            if choice == "0":
                return
            if choice == "1":
                subject = input("Subject: ")
                day = input("Date (YYYY-MM-DD): ").strip()
                minutes = int(input("Duration in minutes: "))
                planner.add(subject, day, minutes)
                print("Session saved.")
            elif choice in ("2", "3", "4"):
                sessions = planner.list()
                if not sessions:
                    print("No sessions yet.")
                    continue
                for i, session in enumerate(sessions, 1):
                    status = "done" if session.completed else "pending"
                    print(f"{i}. {session.day} | {session.subject} | {session.minutes} min | {status}")
                pending = sum(s.minutes for s in sessions if not s.completed)
                print(f"Pending revision: {pending} minutes")
                if choice != "2":
                    selection = int(input("Session number (0 to cancel): "))
                    if selection == 0:
                        continue
                    if not 1 <= selection <= len(sessions):
                        raise ValueError("Unknown session number.")
                    sid = sessions[selection - 1].id
                    if choice == "3":
                        planner.complete(sid)
                        print("Marked complete.")
                    elif input("Delete this session? (y/N): ").strip().lower() == "y":
                        planner.delete(sid)
                        print("Deleted.")
            else:
                print("Unknown option.")
        except (ValueError, OSError) as exc:
            print(f"Could not update planner: {exc}")


def quiz_menu():
    questions = load_questions()
    topics = sorted({q.topic for q in questions})
    print("\nQuiz topics: 0 All")
    for i, topic in enumerate(topics, 1):
        print(f"{i} {topic}")
    selection = int(input("Choose topic: "))
    if not 0 <= selection <= len(topics):
        raise ValueError("Unknown topic.")
    chosen = questions if selection == 0 else [q for q in questions if q.topic == topics[selection - 1]]
    score = 0
    for i, q in enumerate(chosen, 1):
        print(f"\n{i}/{len(chosen)}. {q.prompt}")
        for j, option in enumerate(q.options, 1):
            print(f"  {j}. {option}")
        while True:
            response = input("Answer (q to quit): ").strip().lower()
            if response == "q":
                print(f"Partial score: {score}/{i - 1}")
                return
            try:
                result = correct(q, int(response))
            except ValueError:
                print("Enter a valid option number.")
                continue
            break
        score += int(result)
        print("Correct!" if result else f"Incorrect. Correct answer: {q.options[q.answer - 1]}")
        print(q.explanation)
    print(f"Final score: {score}/{len(chosen)} ({100 * score / len(chosen):.0f}%)")


def main():
    parser = argparse.ArgumentParser(description="Algerian Student Toolkit")
    parser.add_argument("--planner-file", type=Path,
                        default=Path.home() / ".student-study-toolkit" / "planner.json",
                        help="Path to your private revision planner JSON file.")
    args = parser.parse_args()
    print("Algerian Student Toolkit")
    try:
        while True:
            print("\n1 Grade calculator\n2 Revision planner\n3 Practice quizzes\n0 Exit")
            option = input("> ").strip()
            try:
                if option == "0":
                    return
                if option == "1":
                    grade_menu()
                elif option == "2":
                    planner_menu(args.planner_file)
                elif option == "3":
                    quiz_menu()
                else:
                    print("Unknown option.")
            except (ValueError, OSError) as exc:
                print(f"Error: {exc}")
    except (EOFError, KeyboardInterrupt):
        print("\nGoodbye.")


if __name__ == "__main__":
    main()
