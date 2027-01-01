grades = {}

while True:
    print("\n1. Add student  2. Update grade")
    print("3. Print grades  4. Exit")
    choice = input("Choose an option: ")

    if choice == "1":
        name = input("Student name: ").strip()
        if name in grades:
            print("Student already exists.")
        else:
            grades[name] = input("Grade: ").strip().upper()
            print("Student added.")
    elif choice == "2":
        name = input("Student name: ").strip()
        if name in grades:
            grades[name] = input("New grade: ").strip().upper()
            print("Grade updated.")
        else:
            print("Student not found.")
    elif choice == "3":
        if grades:
            for name, grade in grades.items():
                print(name, ":", grade)
        else:
            print("No students yet.")
    elif choice == "4":
        print("Goodbye!")
        break
    else:
        print("Invalid option.")
