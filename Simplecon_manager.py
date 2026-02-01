import json
import os

FILE_NAME = "contacts.json"

def load_contacts():
    if os.path.exists(FILE_NAME):
        with open(FILE_NAME, "r") as file:
            return json.load(file)
    return []

def save_contacts(contacts):
    with open(FILE_NAME, "w") as file:
        json.dump(contacts, file, indent=4)

def add_contact(contacts):
    name = input("Enter name: ")
    phone = input("Enter phone number: ")
    email = input("Enter email address: ")

    contact = {
        "name": name,
        "phone": phone,
        "email": email
    }
    contacts.append(contact)
    save_contacts(contacts)
    print("✅ Contact added successfully!")

def view_contacts(contacts):
    if not contacts:
        print("📭 No contacts found.")
        return

    for index, contact in enumerate(contacts, start=1):
        print(f"\nContact {index}")
        print(f"Name : {contact['name']}")
        print(f"Phone: {contact['phone']}")
        print(f"Email: {contact['email']}")

def edit_contact(contacts):
    view_contacts(contacts)
    if not contacts:
        return

    choice = int(input("\nEnter contact number to edit: ")) - 1
    if 0 <= choice < len(contacts):
        contacts[choice]["name"] = input("New name: ")
        contacts[choice]["phone"] = input("New phone: ")
        contacts[choice]["email"] = input("New email: ")
        save_contacts(contacts)
        print("✏️ Contact updated successfully!")
    else:
        print("❌ Invalid selection!")

def delete_contact(contacts):
    view_contacts(contacts)
    if not contacts:
        return

    choice = int(input("\nEnter contact number to delete: ")) - 1
    if 0 <= choice < len(contacts):
        deleted = contacts.pop(choice)
        save_contacts(contacts)
        print(f"🗑️ Contact '{deleted['name']}' deleted!")
    else:
        print("❌ Invalid selection!")

def main():
    contacts = load_contacts()

    while True:
        print("\n📞 Simple Contact Management System")
        print("1. Add Contact")
        print("2. View Contacts")
        print("3. Edit Contact")
        print("4. Delete Contact")
        print("5. Exit")

        choice = input("Choose an option (1-5): ")

        if choice == "1":
            add_contact(contacts)
        elif choice == "2":
            view_contacts(contacts)
        elif choice == "3":
            edit_contact(contacts)
        elif choice == "4":
            delete_contact(contacts)
        elif choice == "5":
            print("👋 Exiting program. Bye!")
            break
        else:
            print("⚠️ Invalid choice! Try again.")

if __name__ == "__main__":
    main()
