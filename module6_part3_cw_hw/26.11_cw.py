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

#
