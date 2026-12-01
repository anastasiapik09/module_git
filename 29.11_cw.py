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

# 2. Завдання 2.Користувач вводить рядок. Виведіть наступну інформацію:
# ● кількість символів
# ● чи є там слово python
# ● кількість шиплячих літер – szh

text = input("Введіть рядок: ")

length = len(text)
print("Кількість символів: ", length)

if "python" in text.lower():
    print("Слово python є в рядку")
else:
    print("Слова python немає в рядку")

count_szh = 0

for letter in text.lower():
    if letter == "s" or letter == "z" or letter == "h":
        count_szh += 1

print("Кількість шиплячих літер (s,z,h): ", count_szh)

# Завдання 3. Користувач вводить тест. Потрібно замінити всі пробіли
# на дефіси. Виправіть помилку в коді


text = input("Введіть текст: ")
# потрібно записувати результат у змінну
text = text.replace(" ", "-")

print(f"Змінений текст: {text}")

# Завдання 4. Користувач вводить рядок та слово. Порахуйте скільки
# разів це слово зустрічається у рядку.

text = input("Введіть рядок: ")
word = input("Введіть слово: ")

count_result = text.count(word)

print("Слово зустрічається разів: ", count_result)

# Завдання 5
# При оформлені посилки заборонено перевозити
# наступні речі:
# ● ножі
# ● гроші
# ● сильні отрути
# Виправіть помилку в коді

# items.lower - потрібно написати items.lower(), тому що lower() -метод,
# який перетворює всі літери на маленькі.
# потрібно окремо перевірити кожне слово за допомогою in.
items = input("Введіть ваші речі: ")
items = items.lower()

if "ніж" in items or "гроші" in items or "отрута" in items:
    print("У вас є речі які заборонено перевозити")
else:
    print("Оформлено доставку")

# Завдання 6. Користувач вводить текст. Порахуйте скільки в ньому
# літер та цифр.

text = input("Введіть текст: ")

letters = 0
digits = 0

for symbol in text:
    if symbol.isalpha():
        letters += 1
    elif symbol.isdigit():
        digits += 1

print("Кількість літер: ", letters)
print("Кількість цифр: ", digits)

# Завдання 7. Користувач вводить пароль поки не введе його правильно.
# Правильний пароль повинен:
# ● Бути довшим за 8 символів
# ● Містити хоча б одну цифру
# ● Містити хоча б одну літеру

while True:
    password = input("Введіть пароль: ")

    has_digit = False
    has_letter = False

    for symbol in password:
        if symbol.isdigit():
            has_digit = True
        if symbol.isalpha():
            has_letter = True

    if len(password) > 8 and has_digit and has_letter:
        print("Пароль правильний!")
        break
    else:
        print("Пароль неправильний. Спробуйте ще раз.")
