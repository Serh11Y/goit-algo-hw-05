def caching_fibonacci(): # переробив зовнішню функцію, щоб було без аргументів, як у прикладі використання
    cache = {}           # кеш створив словником окремо, а не через аргумент функції            
    def fibonacci(n):
        if n <= 0: return 0  
        elif n == 1: return 1
        elif n in cache: 
            return cache[n]
        else: cache[n] = fibonacci(n - 1) + fibonacci(n - 2)  
# функція fibonacci повертає число із кешу, як і було в завданні п. 2
        return cache[n] 
# функція caching_fibonacci повертає своїм ретюрном саме функцію fibonacci як і було в завданні в п.1    
    return fibonacci(n) # тому тут нічого так і не змінив із ретюрном. не зрозумів що не так
 
while True:                                 
    user_input = input("Введіть значення n як ціле число (або Enter / 'exit' для виходу): ").strip()
    if user_input == "" or user_input.lower() == "exit":
        break
    try: 
        n = int(user_input)
        fib = caching_fibonacci()
        print(f'для числа {n}: "{fib}"')
    except RecursionError: print("занадто велике число для обрахунку") 
    except ValueError:
        print("Введено не ціле число, або не число взагалі.. вихід із програми.")
        break   