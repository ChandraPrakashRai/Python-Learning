def main():
    numbers = [1, 2, 3, 4, 5, 6]
    squares = [number ** 2 for number in numbers]
    evens = [number for number in numbers if number % 2 == 0]
    lookup = {number: number ** 2 for number in numbers}
    print("Squares:", squares)
    print("Even numbers:", evens)
    print("Mapping:", lookup)

if __name__ == "__main__":
    main()
