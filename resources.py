def show_resources():
    resources = {
        "1": {
            "name": "Programming",
            "items": [
                "Python Official Docs - https://docs.python.org/3/",
                "W3Schools Python - https://www.w3schools.com/python/",
                "CS50 / freeCodeCamp - https://www.freecodecamp.org/",
            ],
        },
        "2": {
            "name": "Mathematics",
            "items": [
                "Khan Academy Math - https://www.khanacademy.org/math",
                "Paul's Online Math Notes - https://tutorial.math.lamar.edu/",
                "MIT OpenCourseWare - https://ocw.mit.edu/",
            ],
        },
        "3": {
            "name": "Useful Learning Websites",
            "items": [
                "Coursera - https://www.coursera.org/",
                "edX - https://www.edx.org/",
                "GeeksforGeeks - https://www.geeksforgeeks.org/",
            ],
        },
    }

    while True:
        print("\n=== Study Resources ===")
        print("1. Programming Resources")
        print("2. Mathematics Resources")
        print("3. Useful Learning Websites")
        print("4. Show All Resources")
        print("0. Exit")

        choice = input("Select a subject/option: ").strip()

        if choice == "0":
            print("Exiting Study Resources...")
            break
        elif choice == "4":
            for key, section in resources.items():
                print(f"\n--- {section['name']} ---")
                for item in section["items"]:
                    print(f"- {item}")
        elif choice in resources:
            section = resources[choice]
            print(f"\n--- {section['name']} ---")
            for item in section["items"]:
                print(f"- {item}")
        else:
            print("Invalid choice. Please try again.")


if __name__ == "__main__":
    show_resources()