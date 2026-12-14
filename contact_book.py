import re

PHONE_PATTERN = r"^07\d{8}$"
contacts = {}


def add_contact():
    name = input("Name: ").strip()
    phone = input("Phone (e.g. 0712345678): ").strip()
    if not name:
        print("Name cannot be empty.")
    elif not re.match(PHONE_PATTERN, phone):
        print("Invalid phone. It must start with 07 and have 10 digits.")
    else:
        contacts[name] = phone
        print(f"Saved {name}.")


def search_contact():
    name = input("Name to search: ").strip()
    if name in contacts:
        print(f"{name}: {contacts[name]}")
    else:
        print("Contact not found.")


def delete_contact():
    name = input("Name to delete: ").strip()
    if contacts.pop(name, None) is not None:
        print(f"Deleted {name}.")
    else:
        print("Contact not found.")


def show_all():
    if not contacts:
        print("No contacts yet.")
    for name, phone in contacts.items():
        print(f"{name}: {phone}")


def main():
    while True:
        print("\n1. Add  2. Search  3. Delete  4. Show all  5. Exit")
        choice = input("Choose: ").strip()
        if choice == "1":
            add_contact()
        elif choice == "2":
            search_contact()
        elif choice == "3":
            delete_contact()
        elif choice == "4":
            show_all()
        elif choice == "5":
            print("Goodbye!")
            break
        else:
            print("Invalid choice.")


if __name__ == "__main__":
    main()