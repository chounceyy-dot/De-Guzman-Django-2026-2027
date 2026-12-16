import datetime

notes = []

def show_menu():
    print("\n===== MY NOTEPAD APPLICATION ======")
    print("1. List Notes")
    print("2. Retrieve Notes")
    print("3. Create Notes")
    print("4. Update Notes")
    print("5. Delete Notes")
    print("6. Exit")


def list_notes():
    print("\n====== ALL NOTES =====")

    if len(notes) == 0:
        print("No notes available.")
    else:
        for note in notes:
            print("\nID:", note["id"])
            print("Title:", note["title"])
            print("Description:", note["description"])
            print("Created at:", note["created_at"])
            print("Updated at:", note["updated_at"])


def retrieve_note():
    print("\n===== RETRIEVE NOTE =====")

    note_id = int(input("Enter Note ID: "))

    for note in notes:
        if note["id"] == note_id:
            print("\nNote Found!")
            print("ID:", note["id"])
            print("Title:", note["title"])
            print("Description:", note["description"])
            print("Created at:", note["created_at"])
            print("Updated at:", note["updated_at"])
            return

    print("Note not found.")


def create_note():
    print("\n===== CREATE NOTE =====")

    title = input("Enter Note Title: ")
    description = input("Enter Note Description: ")

    current_time = datetime.datetime.now()

    if len(notes) == 0:
        note_id = 1
    else:
        note_id = notes[-1]["id"] + 1

    note = {
        "id": note_id,
        "title": title,
        "description": description,
        "created_at": current_time,
        "updated_at": current_time
    }

    notes.append(note)

    print("\nNote created successfully!")


def update_note():
    print("\n===== UPDATE NOTE =====")

    note_id = int(input("Enter Note ID to update: "))

    for note in notes:
        if note["id"] == note_id:
            print("Note Found!")

            note["title"] = input("Enter New Title: ")
            note["description"] = input("Enter New Description: ")

            note["updated_at"] = datetime.datetime.now()

            print("\nNote updated successfully!")
            return

    print("Note not found.")


def delete_note():
    print("\n===== DELETE NOTE =====")

    note_id = int(input("Enter Note ID to delete: "))

    for note in notes:
        if note["id"] == note_id:
            notes.remove(note)
            print("\nNote deleted successfully!")
            return

    print("Note not found.")


while True:
    show_menu()

    choice = input("\nEnter your choice: ")

    if choice == "1":
        list_notes()

    elif choice == "2":
        retrieve_note()

    elif choice == "3":
        create_note()

    elif choice == "4":
        update_note()

    elif choice == "5":
        delete_note()

    elif choice == "6":
        print("\nThank you for using My Notepad!")
        break

    else:
        print("\nInvalid choice. Please try again.")
