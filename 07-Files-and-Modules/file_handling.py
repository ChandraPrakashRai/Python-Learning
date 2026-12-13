from pathlib import Path

def main():
    file_path = Path("learning_notes.txt")
    file_path.write_text("Python file handling practice.\n", encoding="utf-8")
    print(file_path.read_text(encoding="utf-8"), end="")

if __name__ == "__main__":
    main()
