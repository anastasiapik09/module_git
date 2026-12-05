# Завдання 1. Користувач вводить слово та індекс. Замініть символ під
# цим індексом на *. Скористайтесь зрізами
# Приклади:
# hello 1 – h*llo
# hello 2 – he*lo

word = input("Введіть слово: ")
index = int(input("Введіть індекс: "))

result = word[:index] + "*" + word[index + 1 :]

print(result)
