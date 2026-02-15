def add_contact(args, contacts):
    if len(args) != 2:
        return "Invalid input. Usage: add <name> <phone>"
    
    name, phone = args
    contacts[name] = phone

    return "Contact added."

def change_contact(args, contacts):
    if len(args) != 2:
        return "Invalid input. Usage: change <name> <new_phone>"
    
    name, new_phone = args
    if name not in contacts:
        return "Contact not found."
    
    contacts[name] = new_phone
    return "Contact updated."

def show_phone(args, contacts):
    if len(args) != 1:
        return "Invalid input. Usage: phone <name>"
    
    name = args[0]
    if name not in contacts:
        return "Contact not found."
    
    return contacts[name]

def show_all(contacts):
    if not contacts:
        return "No contacts found."
    
    return "\n".join(f"{name}: {phone}" for name, phone in contacts.items())