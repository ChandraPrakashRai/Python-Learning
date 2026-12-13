class Student:
    def __init__(self, name: str, roll_number: int):
        self.name = name
        self.roll_number = roll_number

    def display(self) -> None:
        print(f"Name: {self.name}, Roll number: {self.roll_number}")

def main():
    Student("Aman", 101).display()

if __name__ == "__main__":
    main()
