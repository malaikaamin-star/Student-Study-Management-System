tasks = []


def add_task():
    task = input("Enter study task: ").strip()
    if task:
        tasks.append(task)
        print("Task added successfully!")
    else:
        print("Task cannot be empty.")


def view_tasks():
    if not tasks:
        print("No tasks exist.")
        return
    print("\nYour Study Tasks:")
    for number, task in enumerate(tasks, start=1):
        print(f"{number}. {task}")


def delete_task():
    view_tasks()
    if not tasks:
        return
    choice = input("Enter task number to delete: ").strip()
    if choice.isdecimal() and 1 <= int(choice) <= len(tasks):
        removed = tasks.pop(int(choice) - 1)
        print(f"Deleted: {removed}")
    else:
        print("Invalid task number.")


def task_menu():
    while True:
        print("\n--- Study Tasks ---")
        print("1. Add Task")
        print("2. View Tasks")
        print("3. Delete Task")
        print("4. Exit")
        choice = input("Choose an option (1-4): ").strip()

        if choice == "1":
            add_task()
        elif choice == "2":
            view_tasks()
        elif choice == "3":
            delete_task()
        elif choice == "4":
            break
        else:
            print("Invalid choice. Try again.")


if __name__ == "__main__":
    task_menu()