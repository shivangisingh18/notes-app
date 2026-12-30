"""A small notes program that stores notes in a text file."""

FILE_NAME = "notes.txt"


def add_note(text):
    # "a" means append: new text goes at the end of the file
    with open(FILE_NAME, "a", encoding="utf-8") as file:
        file.write(text + "\n")


def read_notes():
    # "r" means read
    try:
        with open(FILE_NAME, "r", encoding="utf-8") as file:
            return file.read().splitlines()
    except FileNotFoundError:
        return []


def main():
    while True:
        print("\n1. Add note\n2. Show notes\n3. Exit")
        choice = input("Choose (1-3): ").strip()

        if choice == "1":
            note = input("Enter your note: ").strip()
            if note:
                add_note(note)
                print("Saved.")
            else:
                print("Empty note, nothing saved.")
        elif choice == "2":
            notes = read_notes()
            if not notes:
                print("No notes yet.")
            for number, note in enumerate(notes, start=1):
                print(f"{number}. {note}")
        elif choice == "3":
            break
        else:
            print("Please enter 1, 2 or 3.")


if __name__ == "__main__":
    main()
