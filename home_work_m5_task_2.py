import re

                                                   
def sum_profit(random_text, generator_numbers):     # довго мучився із вказівником на функцію.. не міг розібратись, підглядав..
    if random_text is not None:                     # не розібрався як підсвітити "random_text" у sum_profit тому додав рандомну умову щоб було хоч щось 
        all_numbers = 0.0                           # перед циклом треба було ініціалузвати змінну
        for i in generator_numbers(random_text):
            all_numbers += i                        # з оцим "i" довго грався.. не те передавав
            #print(f"{all_numbers}")                # це рядок використовува для контролю роботи циклу
        return all_numbers
    return 0.0        
def generator_numbers(random_text): 
    pattern = r"\d+(?:\.\d+)?"                      # підглядав правильний патерн бо щось не давалось воно мені
    for value in re.findall(pattern, random_text):  # отут довго мучився бо додавав вкінці .split("").. але ж результат це list а не string
        yield float(value)     
# встановив розширення Ruff для контролю відповідності РЕР8, була в завданні вимога щодо РЕР8
while True:                                         # весь цей цикл чисто для інтерактиву, взято із попередніх домашок                                          
    user_input = input("Введіть свій текст будь-ласка (або Enter / 'exit' для виходу): ")
    if user_input == "" or user_input.lower() == "exit":
        break
    random_text = user_input
    sum = float(sum_profit(random_text, generator_numbers))
    print(f'результат роботи sum_profit для введеного довільного тексту: "{sum}" ')
  
print("дякую що завітали, приходьте іще :) ")