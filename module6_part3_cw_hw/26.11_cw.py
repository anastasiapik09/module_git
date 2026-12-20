# Завдання 1. Створіть список чисел [1, 8, -5, 9]
# ● Виведіть на екран елементи цього списку
# ● Збільшіть кожне число в 3 рази та виведіть результат
# ● Замініть усі числа більші 10 на 0 та виведіть
# результат

numbers = [1, 8, -5, 9]

print("Початковий список: ")
print(numbers)

for i in range(len(numbers)):
    numbers[i] = numbers[i] * 3

print("Числа збільшені в 3 рази: ")
print(numbers)

for i in range(len(numbers)):
    if numbers[i] > 10:
        numbers[i] = 0

print("Числа після заміни: ")
print(numbers)

# Завдання 2
# Користувач вводить числа, поки не введе -1.
# Збережіть усі ці числа в список. Виведіть їхню кількість,
# суму, мінімальне, максимальне та середнє.
# Скористайтесь функціями min, max, sum, len

numbers = []

while True:
    number = int(input("Введіть число (-1 для завершення): "))

    if number == -1:
        break

    numbers.append(number)

if len(numbers) > 0:
    print("Кількість чисел:", len(numbers))
    print("Сума чисел:", sum(numbers))
    print("Мінімальне число:", min(numbers))
    print("Максимальне число:", max(numbers))

    average = sum(numbers) / len(numbers)
    print("Середнє арифметичне:", average)
else:
    print("Ви не ввели жодного числа.")

# Завдання 3
# Користувач вводить числа, поки не введе 0. Створіть
# два нових списки: з додатніми та від’ємними числами.
# Виведіть елементи обох списків на екран.
# Виправіть помилку в коді

# 1. Створення списків усередині циклу.ерез це списки створювалися заново
# під час кожного повторення циклу. Старі числа видалялися. Потрібно створювати
# списки перед циклом.
positive = []
negative = []

while True:
    number = int(input("Введіть число (0 для завершення): "))

    # 2. Не було умови завершення циклу. Потрібно додати:
    if number == 0:  # Тоді при введенні 0 цикл завершиться.
        break

    # 3. Переплутані умови. Додатні та від'ємні числа переплутані місцями
    if number > 0:
        positive.append(number)
    elif number < 0:
        negative.append(number)

print("Додатні числа:", positive)
print("Від'ємні числа:", negative)

# Завдання 4
# Користувач вводить зарплати співробітників, поки не
# введе -1. Після чого вводить відсоток на який треба
# збільшити усім зарплату.
# Виведіть нові зарплати

salaries = []

while True:
    salary = int(input("Введіть зарплату співробітника (-1 для завершення): "))

    if salary == -1:
        break

    salaries.append(salary)

percent = int(input("На скільки відсотків збільшити зарплату? "))

for salary in salaries:
    new_salary = salary + salary * percent / 100
    print("Нова зарплата: ", new_salary)

# # Завдання 5
# Користувач вводить кількість днів, після чого
# температуру повітря кожного дня.
# Збережіть температури у список
# Для кожного дня порахуйте різницю температур з
# попереднім днем.
# Виправіть помилку в коді

days = int(input("Введіть кількість днів: "))

temperatures = []

for i in range(days):
    temperature = float(input(f"Введіть температуру за {i + 1}-й день: "))
    temperatures.append(temperature)

print("Температури: ", temperatures)

for i in range(1, days):
    difference = temperatures[i] - temperatures[i - 1]
    print(f"Різниця температур за {i + 1}-й день: {difference}")

# Завдання 6
# Створіть застосунок банк. Є список з рахунками
# клієнтів.
# Користувач вибирає одну з команд
# ● Додати клієнта
# ● Видалити клієнта
# ● Поповнити рахунок
# ● Зняти кошти
# ● Вихід
# При додаванні клієнта, добавте рахунок в 0грн в
# кінець списку.
# В інших випадках запросіть ID(індекс) клієнта і якщо
# він вірний, то проведіть операцію

accounts = []

while True:
    print("\n=== БАНК ===")
    print("1. Додати клієнта")
    print("2. Видалити клієнта")
    print("3. Поповнити рахунок")
    print("4. Зняти кошти")
    print("5. Вихід")

    choice = input("Виберіть команду: ")

    if choice == "1":
        accounts.append(0)
        print("Клієнта додано!")

    elif choice == "2":
        client_id = int(input("Введіть ID клієнта: "))

        if 0 <= client_id < len(accounts):
            accounts.pop(client_id)
            print("Клієнта видалено!")
        else:
            print("Неправильний ID клієнта.")

    elif choice == "3":
        client_id = int(input("Введіть ID клієнта: "))

        if 0 <= client_id < len(accounts):
            amount = float(input("Введіть суму поповнення: "))
            if amount > 0:
                accounts[client_id] += amount
                print("Рахунок поповнено!")
            else:
                print("Сума повинна бути більшою за 0.")
        else:
            print("Неправильний ID клієнта.")

    elif choice == "4":
        client_id = int(input("Введіть ID клієнта: "))

        if 0 <= client_id < len(accounts):
            amount = float(input("Введіть суму зняття: "))

            if amount > 0 and amount <= accounts[client_id]:
                accounts[client_id] -= amount
                print("Кошти знято!")
            elif amount <= 0:
                print("Сума повинна бути більшою за 0.")
            else:
                print("Недостатньо коштів на рахунку.")
        else:
            print("Неправильний ID клієнта.")

    elif choice == "5":
        print("Дякуємо за використання нашого банку!")
        break

    else:
        print("Невідома команда.")

    print("Рахунки клієнтів:", accounts)
