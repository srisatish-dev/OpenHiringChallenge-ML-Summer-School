"""Day 3: Input/Output Formatting Practice."""

import argparse


def format_learner_summary(name: str, hours_studied: float, exercises_done: int) -> str:
    """Format a structured summary string from user input values."""
    avg_minutes = (hours_studied * 60) / exercises_done if exercises_done > 0 else 0.0
    return (
        f"Learner: {name} | Study Hours: {hours_studied:.1f} | "
        f"Exercises: {exercises_done} | Avg/Exercise: {avg_minutes:.1f} mins"
    )


def main() -> None:
    parser = argparse.ArgumentParser(description="Day 3 Input/Output practice")
    parser.add_argument("--demo", action="store_true", help="Run with non-interactive sample values")
    args = parser.parse_args()

    if args.demo:
        name, hours, count = "Sample Learner", 3.5, 5
    else:
        name = input("Enter learner name: ").strip() or "Learner"
        hours = float(input("Enter study hours: "))
        count = int(input("Enter exercises completed: "))

    summary = format_learner_summary(name, hours, count)
    assert "Avg/Exercise:" in summary
    print(summary)


if __name__ == "__main__":
    main()
