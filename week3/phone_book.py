# Week 3 - Task 2: Menu-Driven Phone Book

contacts = {}

def add_contact():
    name = input("Enter contact name: ").strip()
    number = input("Enter phone number: ").strip()

    if name and number:
        contacts[name] = number
        print("Contact added successfully!")
    else:
        print("Name and phone number cannot be empty.")

def search_contact():
    name = input("Enter name to search: ").strip()

    if name in contacts:
        print("Phone Number:", contacts[name])
    else:
        print("Contact not found.")

def update_contact():
    name = input("Enter name to update: ").strip()

    if name in contacts:
        number = input("Enter new phone number: ").strip()
        if number:
            contacts[name] = number
            print("Contact updated successfully!")
        else:
            print("Phone number cannot be empty.")
    else:
        print("Contact not found.")

def delete_contact():
    name = input("Enter name to delete: ").strip()

    if name in contacts:
        del contacts[name]
        print("Contact deleted successfully!")
    else:
        print("Contact not found.")

while True:
    print("\n----- PHONE BOOK MENU -----")
    print("1. Add Contact")
    print("2. Search Contact")
    print("3. Update Contact")
    print("4. Delete Contact")
    print("5. Exit")

    choice = input("Enter your choice: ").strip()

    if choice == "1":
        add_contact()
    elif choice == "2":
        search_contact()
    elif choice == "3":
        update_contact()
    elif choice == "4":
        delete_contact()
    elif choice == "5":
        print("Exiting Phone Book. Goodbye!")
        break
    else:
        print("Invalid choice. Please try again.")
