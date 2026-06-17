def add_contact(args, contacts):
    name, phone = args
    contacts[name] = phone
    return "Contact added"
def change_contact(args, contacts):
    name, phone = args
    contacts[name] = phone
    return "Contact changed"
def check_phone(args, contacts):
    name  = args[0]
    if name in contacts:
        return contacts[name]
    else:
        return "Contact not found"
def all_contacts(contacts):
    if not contacts:
        return "Contacts not found"
    result = ""
    for name, phone in contacts.items():
        result += f"{name}: {phone}\n"
    return result.strip()