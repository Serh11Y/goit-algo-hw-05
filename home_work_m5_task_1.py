def caching_fibonacci():  # все було зроблено як у зразку, крім одного моменту
    cache = {}            # в ретюрн треба було повертати вказівник на функцію взагалі без дужок
    def fibonacci(n):
        if n <= 0: return 0  
        elif n == 1: return 1
        elif n in cache: 
            return cache[n]
        else: cache[n] = fibonacci(n - 1) + fibonacci(n - 2)  
        return cache[n] 
    return fibonacci      # оскільки я спочатку повертав із дужками то мусив додати "n", бо не працювало.. 

while True:                                 
    user_input = input("Введіть значення n як ціле число (або Enter / 'exit' для виходу): ").strip()
    if user_input == "" or user_input.lower() == "exit":
        break
    try: 
        n = int(user_input)
        fib = caching_fibonacci()
        print(fib(5))   
        print(fib(10))  
        print(fib(15))
        # переробив вивід таким чином щоб введений аргумент "n" передавався до "fib"
        print(f'результат виконання функції для "fib" = {fib(n)}') 
    except RecursionError: print("занадто велике число для обрахунку") 
    except ValueError:
        print("Введено не ціле число, або не число взагалі.. вихід із програми.")
        break   