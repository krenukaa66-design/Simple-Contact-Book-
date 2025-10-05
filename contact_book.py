
def display_contacts(contacts):
    if contacts:
        print("\nYour Contacts:")
        for name, details in contacts.items():
            print(f"Name: {name}, Phone: {details['phone']}, Email: {details['email']}")
    else:
        print("\nNo contacts found!")

def contact_book():
    contacts = {}
    while True:
        print("\n1. Add Contact")
        print("2. View Contacts")
        print("3. Delete Contact")
        print("4. Exit")
        choice = input("Choose an option: ")

        if choice == "1":
            name = input("Enter contact name: ")
            phone = input("Enter phone number: ")
            email = input("Enter email address: ")
            contacts[name] = {"phone": phone, "email": email}
        elif choice == "2":
            display_contacts(contacts)
        elif choice == "3":
            name = input("Enter the name of the contact to delete: ")
            if name in contacts:
                del contacts[name]
                print(f"Contact {name} deleted.")
            else:
                print("Contact not found!")
        elif choice == "4":
            break
        else:
            print("Invalid choice. Try again.")

contact_book()
