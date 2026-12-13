students = {}

def add_student():
    roll = input("Enter roll number: ").strip()
    if not roll:
        print("Roll number cannot be empty.")
        return
    if roll in students:
        print("That roll number already exists.")
        return
    name = input("Enter student name: ").strip()
    if not name:
        print("Name cannot be empty.")
        return
    students[roll] = name
    print("Student added successfully.")

def view_students():
    if not students:
        print("No student records found.")
        return
    for roll, name in students.items():
        print(f"Roll: {roll} | Name: {name}")

def search_student():
    roll = input("Enter roll number to search: ").strip()
    name = students.get(roll)
    print(f"Found: {name}" if name else "Student not found.")

def main():
    while True:
        print("\n--- Student Management ---")
        print("1. Add student  2. View students  3. Search  4. Exit")
        choice = input("Choose: ").strip()
        if choice == "1":
            add_student()
        elif choice == "2":
            view_students()
        elif choice == "3":
            search_student()
        elif choice == "4":
            break
        else:
            print("Invalid option.")

if __name__ == "__main__":
    main()
