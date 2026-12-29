
from tasks import run_tasks
from timetable import show_timetable
from resources import show_resources
from marks import calculate_marks
from profile import show_profile


def main():

    while True:

        print("\n================================")
        print(" STUDENT STUDY MANAGEMENT SYSTEM")
        print("================================")

        print("1. Manage Study Tasks")
        print("2. View Study Timetable")
        print("3. Study Resources")
        print("4. Marks Calculator")
        print("5. Student Profile")
        print("6. Exit")

        choice = input("\nEnter your choice: ")

        if choice == "1":
            run_tasks()

        elif choice == "2":
            show_timetable()

        elif choice == "3":
            show_resources()

        elif choice == "4":
            calculate_marks()

        elif choice == "5":
            show_profile()

        elif choice == "6":
            print("Thank you for using Student Study Management System!")
            break

        else:
            print("Invalid choice! Please try again.")


if __name__ == "__main__":
    main()
