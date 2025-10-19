
'''
Splits the user input into command and parameters.
'''
def parse_input(user_input):
    cmd, *params = user_input.split()
    cmd = cmd.strip().lower()
    return cmd, *params

'''
Add contact to the contact list.
'''
def add_contact(params, contacts):
    name, phone = params
    contacts[name] = phone
    return "Contact added."

'''
Change contact's phone number.
'''
def change_contact(params, contacts):
    name, phone = params
    contacts[name] = phone
    return "Contact changed."

'''
Show contact's phone number.
'''
def show_contact(name, contacts):
    return contacts.get(name, "Contact not found.")

''' 
Show all contacts.
'''
def show_all_contacts(contacts):
    if not contacts:
        return "No contacts found."
    result = []
    for name, phone in contacts.items():
        result.append(f"{name}: {phone}")
    return "\n".join(result)


'''
Routes the main cycle of the program.
Type hello to get a greeting.
Type add <name> <phone> to add a contact.
Type change <name> <phone> to change a contact's phone number.
Type phone <name> to show a contact's phone number.
Type all to show all contacts.
'''
def main():
    contacts = {}
    print("Welcome to the assistant bot!")
    while True:
        user_input = input("Enter command: ")
        command, *args = parse_input(user_input)

        if command in ["close", "exit"]:
            print("Good bye!")
            break
        elif command == "hello":
            print("How can I help you?")
        elif command == "add":
            print(add_contact(args, contacts))
        elif command == "change":
            print(change_contact(args, contacts))
        elif command == "phone":
            print(show_contact(args[0], contacts))
        elif command == "all":
            print(show_all_contacts(contacts))
        else:
            print("Invalid command")
        

if __name__ == "__main__":
    main()