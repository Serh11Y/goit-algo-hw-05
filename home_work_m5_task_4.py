def input_error(func):                                   
    def inner(*args, **kwargs):                          # тіло декоратора просто зкопіював із ДЗ.. 
        try:
            return func(*args, **kwargs)
        except ValueError:
            return "Enter the arguments for the command" # а отак коректно ретюкрнити?  
        except KeyError:                                 # чому через "print" не можна, а отак можна?
            return "Enter the arguments for the command" # в обох випадках крім строки нічого наче не вертається
        except IndexError:                               # дякую 
            return "Enter the arguments for the command" 
    return inner            

@input_error                                             # обгорнув декораторами 4 функції
def parse_input(user_input):                     
    cmd, *args = user_input.split()
    cmd = cmd.strip().lower()
    return cmd, *args

@input_error                                                
def add_contact(args, contacts):                 
    name, phone = args
    contacts[name] = phone
    return "Contact added."

@input_error                                                
def change_contact(args, contacts):              
    name, phone = args
    contacts[name] = phone
    return "Contact changed."

def all_contacts(contacts):                     
    return list(contacts.items())

@input_error                                                
def phone_username(args, contacts):             
    name = args[0]                     
    return contacts[name] #contacts.get(name)            # побачив "KeyError - дякую"

def main():                                              # тут прибрав два Try-except блоки і переписав "else" щоб було гарніше                     
    contacts ={}                                         # все інше без змін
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
        else:                                               
            print('Invalid command. Only "add", "hello", "all", "change", "phone" commands are valid')
            print('to go out just type "exit" of "close"')               

if __name__ == "__main__":
    main()