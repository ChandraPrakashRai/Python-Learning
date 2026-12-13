def main():
    text = "  Learn Python Programming  "
    cleaned = text.strip()
    print("Trimmed:", cleaned)
    print("Uppercase:", cleaned.upper())
    print("Lowercase:", cleaned.lower())
    print("Words:", cleaned.split())
    print("Replace:", cleaned.replace("Python", "Programming"))

if __name__ == "__main__":
    main()
