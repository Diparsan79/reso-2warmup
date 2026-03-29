import argparse
import sys
import os
import json

CONTACTS_FILE = "contacts.json"

def load_contacts():
    if not os.path.exists(CONTACTS_FILE):
        return []
    with open(CONTACTS_FILE, "r") as file:
        return json.load(file)

def save_contacts(contacts):
    with open(CONTACTS_FILE, "w") as file:
        json.dump(contacts, file, indent=2)

def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("name", type=str, nargs="?", help="Name of contact")
    parser.add_argument("email", type=str, nargs="?", help="Email of contact")
    parser.add_argument("-d", "--delete", type=int, help="Delete a contact by ID")
    parser.add_argument("-l", "--list", action="store_true", help="List all contacts")
    args = parser.parse_args()

    if len(sys.argv) == 1:
        parser.print_help(sys.stderr)
        sys.exit(1)

    if args.list:
        contacts = load_contacts()
        for contact in contacts:
            print(f"{contact['id']}: {contact['name']} - {contact['email']}")
        sys.exit(0)

    elif args.delete:
        contacts = load_contacts()
        new_contacts = []
        for contact in contacts:
            if contact["id"] != args.delete:
                new_contacts.append(contact)
        save_contacts(new_contacts)
        print(f"Contact with ID {args.delete} deleted")

    elif args.name and args.email:
        contacts = load_contacts()
        if len(contacts) == 0:
            new_id = 1
        else:
            new_id = contacts[-1]["id"] + 1
        contacts.append({"id": new_id, "name": args.name, "email": args.email})
        save_contacts(contacts)
        print(f"Contact {args.name} added with ID of {new_id}")
if __name__ == "__main__":
    main()