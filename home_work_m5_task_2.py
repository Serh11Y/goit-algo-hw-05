import re

                                                   
def sum_profit(user_input, func):     
    return sum(func(user_input))             # дякую. зрозумів
    
def generator_numbers(user_input): 
    pattern = r"\d+(?:\.\d+)?"                         
    for value in re.findall(pattern, user_input):  
        yield float(value)     

while True:                                         
    user_input = input("Введіть свій текст (або Enter / 'exit' для виходу): ")
    if user_input == "" or user_input.lower() == "exit":
        break
    # змінив "sum" на "result", бо воно конфліктувало із новим видом повернення із функції
    result = sum_profit(user_input, generator_numbers) 
    print(f'результат роботи sum_profit тексту: "{result}" ')