def main():
    student = {"name": "Aman", "roll_number": 101, "course": "Computer Science"}
    print("Name:", student.get("name"))
    student["marks"] = 88
    for key, value in student.items():
        print(f"{key}: {value}")

if __name__ == "__main__":
    main()
