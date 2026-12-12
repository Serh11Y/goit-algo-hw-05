def caching_fibonacci(n, cache={}):                       # приклад викоринання кешу побачив на уроці ментора до модуля 5, там було схоже але по факторіалу    
    def fibonacci(n):
        if n <= 0: return 0                               # згіднго із шаблоном-псевдокодом при від'ємних треба виводити 0 тож, нехай так і буде
        elif n == 1: return 1
        elif n in cache: 
            return cache[n]
        else: cache[n] = fibonacci(n - 1) + fibonacci(n - 2)   
        # result = cache[n]                               # занотовані рядки використовував для перевірки етапів роботи завдання та коригування процесу 
        # print(f"що всередині в словника cache на даний момент: {cache.items()}")
        # print('{} іще не у кеші {}'.format(n, result))
        return cache[n]
    return fibonacci(n)
 
while True:                                              # намагався додати інтерактиву трохи, але заплутався поки робив і мало не поламав усе..
    user_input = input("Введіть значення n як ціле число (або Enter / 'exit' для виходу): ").strip()
    if user_input == "" or user_input.lower() == "exit":
        break
    try: 
        n = int(user_input)
        fib = caching_fibonacci(n)
        print(f'результат роботи caching_fibonacci для введеного числа {n}: "{fib}" ')
    except RecursionError: print("друже, вийде занадто велике число, пробач але я пас..") 
    except ValueError:
        print("Введено не ціле число, або не число взагалі.. ну короче там щось не так — вихід із програми.")
        break   
print("дякую що завітали, приходьте іще :) ")
