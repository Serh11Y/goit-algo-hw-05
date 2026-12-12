def input_error(func):                                       # так наче значно легше ніж через try-except
    def inner(*args, **kwargs):                              # тіло декоратора просто зкопіював із ДЗ.. і воно працює саме по собі
        try:
            if func(*args, **kwargs) == None:                # оце додав для краси по підловив результат "None" при певних обставинах
                return print("значення такого користувача відсутнє:")
            else: return func(*args, **kwargs)
        except ValueError:
            return "Enter the arguments for the command in a proper way" 
        except KeyError:
            return "KeyError"                                # при різних спробах не міг підловити момент настання "KeyError", тому назву залишив саме такою щоб підловити момент коли раптом воно вилізе 
        except IndexError:
            return "Enter the arguments for the command in a proper way"
    return inner

@input_error                                                 # обгорнув декораторами 4 функції, хоча планував обгортати лише 3, один тут     
def parse_input(user_input):                     
    cmd, *args = user_input.split()
    cmd = cmd.strip().lower()
    return cmd, *args

@input_error                                                 # тут
def add_contact(args, contacts):                 
    name, phone = args
    contacts[name] = phone
    return "Contact added."

@input_error                                                 # тут
def change_contact(args, contacts):              
    name, phone = args
    contacts[name] = phone
    return "Contact changed."

def all_contacts(contacts):                     
    return list(contacts.items())

@input_error                                                # і тут
def phone_username(args, contacts):             
    name = args[0]                     
    return contacts.get(name)

def main():                                                 # тут прибрав два Try-except блоки і переписав "else" щоб було гарніше                     
    contacts ={}                                            # все інше без змін
    print("Welcome to the assistant bot!")
    while True:
        user_input = input("Enter a command: ")
        command, *args = parse_input(user_input)
        if command in ["close", "exit"]:
            print("Good bye!")
            break
        elif command == "add":
            print(add_contact(args, contacts))
        elif command == "hello":
            print("How can I help you?")
        elif command == "all":
            print(all_contacts(contacts))
        elif command == "change":                     
            print(change_contact(args, contacts))     
        elif command == "phone":
            print(phone_username(args, contacts))
        else:                                               # без "else" щось не виходило, але я і не сильно намагався переробити
            print('Invalid command. I`m waiting for only "add", "hello", "all", "change", "phone" commands')
            print('If you want to finish your expirience here - just type "exit" of "close"')               

if __name__ == "__main__":
    main()