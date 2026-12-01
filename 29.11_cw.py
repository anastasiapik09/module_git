# Завдання 1. Користувач вводить рядок та символ. Порахуйте скільки
# разів цей символ зустрічається у рядку.
# Зробіть двома способами:
# ● з методом count
# ● з циклом for
# Приклад:
# В “it is amazing” символ “і” зустрічається 3 рази

text = input("Введіть рядок: ")
symbol = input("Введіть символ: ")

# метод count()

count_result = text.count(symbol)

print("Результат за допомогою count(): ", count_result)

# цикл for

count_for = 0

for letter in text:
    if letter == symbol:
        count_for += 1

print("Результат за допомогою циклу for: ", count_for)
