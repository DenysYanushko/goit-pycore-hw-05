def input_error(func):
    def inner(*args, **kwargs):
        try:
            return func(*args, **kwargs)
        except KeyError:
            return "Contact not found."
        except ValueError:
            return "Give me name and phone please."
        except IndexError:
            return "Not enough arguments."
    return inner


@input_error
def add_contact(args, contacts):
    name, phone = args
    contacts[name] = phone
    return "Contact added."


@input_error
def change_contact(args, contacts):
    name, phone = args
    if name not in contacts:
        raise KeyError
    contacts[name] = phone
    return "Contact updated."


@input_error
def get_phone(args, contacts):
    name = args[0]
    return contacts[name]


@input_error
def show_all(contacts):
    if not contacts:
        return "No contacts yet."
    result = []
    for name, phone in contacts.items():
        result.append(f"{name}: {phone}")
    return "\n".join(result)


def parse_command(user_input):
    parts = user_input.strip().split()
    command = parts[0].lower()

    if len(parts) > 1:
        args = parts[1:]
    else:
        args = []

    return command, args


def main():
    contacts = {}

    print("Enter a command:")

    while True:
        user_input = input("> ")

        if not user_input:
            print("Enter the argument for the command")
            continue

        command, args = parse_command(user_input)

        if command == "add":
            if len(args) < 2:
                print("Enter the argument for the command")
                continue
            print(add_contact(args, contacts))

        elif command == "change":
            if len(args) < 2:
                print("Enter the argument for the command")
                continue
            print(change_contact(args, contacts))

        elif command == "phone":
            if len(args) < 1:
                print("Enter the argument for the command")
                continue
            print(get_phone(args, contacts))

        elif command == "all":
            print(show_all(contacts))

        elif command in ["exit", "close", "quit"]:
            print("Good bye!")
            break

        else:
            print("Unknown command. Try again.")


if __name__ == "__main__":
    main()
