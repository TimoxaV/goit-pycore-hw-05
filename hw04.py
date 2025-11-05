import re

phone_pattern = re.compile(r"^[+]?\d+$")

def input_error(func):
    def inner(*args, **kwargs):
        try:
            return func(*args, **kwargs)
        except ValueError:
            return "Give me valid name and phone please"
        except IndexError:
            return "Not enough arguments for processing"
        except KeyError:
            return "No contact with that name"

    return inner


def parse_input(user_input):
    parts = user_input.strip().split()
    if not parts:
        return "", []
    cmd = parts[0].lower()
    args = parts[1:]
    return cmd, args


@input_error
def add_contact(args, contacts):
    name, phone = args[0], args[1]
    if not phone_pattern.match(phone):
        raise ValueError
    contacts[name] = phone
    return f"Contact added."


@input_error
def change_contact(args, contacts):
    name, phone = args[0], args[1]
    if not phone_pattern.match(phone):
        raise ValueError
    if name not in contacts:
        raise KeyError
    contacts[name] = phone
    return f"Contact updated."



@input_error
def show_phone(args, contacts):
    name = args[0]
    if name not in contacts:
        raise KeyError
    return f"{contacts[name]}"


@input_error
def show_all(contacts):
    if not contacts:
        return "No contacts found."
    result = ["All contacts:"]
    for name, phone in contacts.items():
        result.append(f"{name}: {phone}")
    return "\n".join(result)


def main():
    contacts = {}
    print("Welcome to the assistant bot!")

    while True:
        user_input = input("Enter a command: ")
        command, args = parse_input(user_input)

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
            print(show_phone(args, contacts))

        elif command == "all":
            print(show_all(contacts))

        elif command == "":
            continue

        else:
            print("Invalid command.")


if __name__ == "__main__":
    main()
