contacts = []

while True:
    print("\n===== CONTACT BOOK =====")
    print("1. Add Contact")
    print("2. View Contacts")
    print("3. Search Contact")
    print("4. Update Contact")
    print("5. Delete Contact")
    print("6. Exit")

    choice = input("Enter your choice: ")

    if choice == '1':
        name = input("Enter name: ")
        phone = input("Enter phone: ")
        email = input("Enter email: ")
        address = input("Enter address: ")

        contact = {
            "name": name,
            "phone": phone,
            "email": email,
            "address": address
        }

        contacts.append(contact)
        print(" Contact added!")

    elif choice == '2':
        if not contacts:
            print("No contacts found!")
        else:
            for i, c in enumerate(contacts):
                print(f"\nContact {i+1}")
                print("Name:", c["name"])
                print("Phone:", c["phone"])
                print("Email:", c["email"])
                print("Address:", c["address"])

    elif choice == '3':
        search = input("Enter name to search: ")
        found = False

        for c in contacts:
            if c["name"].lower() == search.lower():
                print("Found Contact:")
                print(c)
                found = True

        if not found:
            print("Contact not found!")


    elif choice == '4':
        name = input("Enter name to update: ")

        for c in contacts:
            if c["name"].lower() == name.lower():
                c["phone"] = input("Enter new phone: ")
                c["email"] = input("Enter new email: ")
                c["address"] = input("Enter new address: ")
                print(" Contact updated!")

    elif choice == '5':
        name = input("Enter name to delete: ")

        for c in contacts:
            if c["name"].lower() == name.lower():
                contacts.remove(c)
                print("🗑️ Contact deleted!")

    elif choice == '6':
        print("Goodbye!")
        break

    else:
        print("Invalid choice!")