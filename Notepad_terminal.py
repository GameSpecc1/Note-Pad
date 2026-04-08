def load_notes():
    try:
        with open("notes.txt", "r") as file:
            notes = file.readlines()
            return [notes.strip() for notes in notes]
    except FileNotFoundError:
        return []
    
def save_notes(notes):
    with open("notes.txt", "w") as file:
        for note in notes :
            file.write(note + "\n")
            
def main():
    notes = load_notes()
    while True:
        print("\nNotepad Terminal")
        print("1. View Notes")
        print("2. Add Note")
        print("3. Exit")
        
        choice = input("Choose an option: ")
        
        if choice == "1":
            if notes:
                print("\nYour Notes:")
                for idx, note in enumerate(notes, 1):
                    print(f"{idx}. {note}")
            else:
                print("\nNo notes found.")
                
        elif choice == "2":
            new_note = input("Enter your note: ")
            notes.append(new_note)
            save_notes(notes)
            print("Note added successfully!")
            
        elif choice == "3":
            print("Exiting Notepad Terminal. Goodbye!")
            break
        else:
            print("Invalid option. Please try again.")
            
if __name__ == "__main__":
    main()