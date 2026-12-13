def main():
    numbers = [1, 2, 3, 4, 5]
    squares = list(map(lambda number: number ** 2, numbers))
    even_numbers = list(filter(lambda number: number % 2 == 0, numbers))
    print("Squares:", squares)
    print("Even numbers:", even_numbers)

if __name__ == "__main__":
    main()
