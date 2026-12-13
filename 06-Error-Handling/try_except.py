def main():
    try:
        first = float(input("Enter first number: "))
        second = float(input("Enter second number: "))
        print("Result:", first / second)
    except ValueError:
        print("Please enter valid numbers.")
    except ZeroDivisionError:
        print("A number cannot be divided by zero.")
    finally:
        print("Calculation finished.")

if __name__ == "__main__":
    main()
