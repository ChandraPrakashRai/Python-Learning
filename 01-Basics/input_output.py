def main():
    name = input("Enter your name: ").strip()
    print(f"Welcome, {name or 'Learner'}!")
    raw_age = input("Enter your age: ").strip()
    if raw_age.isdigit():
        print(f"Next year, you will be {int(raw_age) + 1}.")
    else:
        print("Please enter your age as a whole number.")

if __name__ == "__main__":
    main()
