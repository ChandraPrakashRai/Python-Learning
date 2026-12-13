def greet(name: str, message: str = "Welcome") -> str:
    return f"{message}, {name}!"

def add(*numbers: float) -> float:
    return sum(numbers)

def show_profile(**details: str) -> None:
    for key, value in details.items():
        print(f"{key}: {value}")

def main():
    print(greet("Chandra"))
    print(greet("Aman", "Good morning"))
    print("Sum:", add(10, 20, 30))
    show_profile(name="Riya", role="Developer")

if __name__ == "__main__":
    main()
