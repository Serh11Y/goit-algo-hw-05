import re

                                                   
def sum_profit(random_text, generator_numbers):     
# у мене цикл "for" був зміщений, тому все гасло без умови... Ви праві, все і так працює - неуважний           
    all_numbers = sum(generator_numbers(random_text))  # треба вчити такі штуки як "sum".. іще "плаваю"..
    return all_numbers
    
def generator_numbers(random_text): 
    pattern = r"\d+(?:\.\d+)?"                         # підглядав правильний патерн 
    for value in re.findall(pattern, random_text):  
        yield float(value)     

while True:                                         
    user_input = input("Введіть свій текст (або Enter / 'exit' для виходу): ")
    if user_input == "" or user_input.lower() == "exit":
        break
    random_text = user_input
    sum = float(sum_profit(random_text, generator_numbers))
    print(f'результат роботи sum_profit тексту: "{sum}" ')