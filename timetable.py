# timetable.py
# Member 3 - Study Timetable Module

WEEKLY_TIMETABLE = {
    "Monday": [
        ("09:00 AM - 10:30 AM", "Programming Fundamentals (Python)"),
        ("11:00 AM - 12:30 PM", "Calculus"),
        ("02:00 PM - 03:00 PM", "AICT Lab / Revision"),
    ],
    "Tuesday": [
        ("09:30 AM - 11:00 AM", "Discrete Mathematics"),
        ("11:30 AM - 01:00 PM", "Physics"),
        ("03:00 PM - 04:00 PM", "Practice Problems"),
    ],
    "Wednesday": [
        ("09:00 AM - 10:30 AM", "Programming Fundamentals (Python)"),
        ("11:00 AM - 12:30 PM", "Calculus"),
        ("02:30 PM - 03:30 PM", "Notes Summary"),
    ],
    "Thursday": [
        ("09:30 AM - 11:00 AM", "Discrete Mathematics"),
        ("11:30 AM - 01:00 PM", "AICT"),
        ("03:00 PM - 04:00 PM", "Past Papers Practice"),
    ],
    "Friday": [
        ("09:00 AM - 10:30 AM", "Physics"),
        ("11:00 AM - 12:00 PM", "Weekly Review & Pending Tasks"),
    ],
    "Saturday": [
        ("10:00 AM - 11:30 AM", "Coding Practice / Mini Project"),
        ("01:00 PM - 02:30 PM", "Math & Concept Revision"),
    ],
    "Sunday": [
        ("11:00 AM - 12:00 PM", "Light Revision & Next Week Planning"),
    ],
}


def display_day_timetable(day: str) -> None:
    """Display the study timetable for a specific day."""
    formatted_day = day.strip().capitalize()
    sessions = WEEKLY_TIMETABLE.get(formatted_day)

    if not sessions:
        print(f"\nNo timetable found for '{day}'. Try Monday to Sunday.")
        return

    print(f"\n=== {formatted_day} Study Timetable ===")
    for timing, subject in sessions:
        print(f"  - {timing} | {subject}")


def display_weekly_timetable() -> None:
    """Display the full weekly timetable organized by days."""
    print("\n================ WEEKLY STUDY TIMETABLE ================")
    for day, sessions in WEEKLY_TIMETABLE.items():
        print(f"\n[{day}]")
        for timing, subject in sessions:
            print(f"  {timing:<22} -> {subject}")
    print("=======================================================")


def timetable_menu() -> None:
    """Interactive menu for Member 3 module."""
    while True:
        print("\n--- Study Timetable Menu ---")
        print("1. View full weekly timetable")
        print("2. View timetable for a specific day")
        print("3. Exit")

        choice = input("Enter your choice (1-3): ").strip()

        if choice == "1":
            display_weekly_timetable()
        elif choice == "2":
            day = input("Enter day (e.g., Monday): ").strip()
            display_day_timetable(day)
        elif choice == "3":
            print("Exiting Study Timetable.")
            break
        else:
            print("Invalid choice. Please enter 1, 2, or 3.")


if __name__ == "__main__":
    timetable_menu()