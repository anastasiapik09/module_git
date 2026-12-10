import random

# Завдання 1
# Напишіть функцію яка виводить на екран елементи
# списку, кожен на окремому рядку та з невеликим
# відступом(4 пробіли). Перед елементами списку треба ще
# вивести певну фразу
# Якщо список порожній, то просто вивести фразу:
# Список порожній
# Параметри:
# ● list – сам список
# ● str – фраза на початку


def show_list(items, heading):
    if len(items) == 0:
        print("Список порожній")
    else:
        print(heading)

        for item in items:
            print("    " + item)


products = ["Молоко", "Хліб", "Яйця", "Сир"]
show_list(products, "Вміст кошика")

# Завдання 2
# Напишіть функцію, яка повертає список тих імен, які
# починаються на певну літеру
# Параметри:
# ● list – список всіх імен
# ● str – літера, може бути малою
# Результат: list – список імен, які починаються на
# потрібну літеру
# Виправіть помилку в коді

# Має бути:
# 1. for name in names. Потрібно перебирати імена, а не їхні індекси.
# 2. name[0]. Перша літера має індекс 0
# 3. == . Для порівняння використовуємо ==
# 4. append(name). Додаємо ціле ім'я, а не літеру.
# 5. return correct_names. Повертаємо відфільтрований список.
# 6. find_names(names, "а"). Аргументи мають відповідати порядку параметрів функції.


def find_names(names, letter):
    correct_names = []

    for name in names:
        if name[0].lower() == letter.lower():
            correct_names.append(name)

    return correct_names


names = ["Анна", "Андрій", "Олег", "Олександр", "Марія", "Артем"]
filtered_names = find_names(names, "а")

print(filtered_names)

# Завдання 3
# Напишіть функцію яка видаляє певний елемент зі
# списку.
# Параметри:
# ● list – список елементів
# ● str – елемент для видалення
# Функція нічого не повертає, список повинен
# змінитися за межами функції


def remove_item(items, element):
    if element in items:
        items.remove(element)


products = ["Молоко", "Хліб", "Яйця", "Сир"]

remove_item(products, "Хліб")

print(products)

# Завдання 4
# Напишіть програму для плейлисту
# Функціонал:
# 1. показати плейлист
# 2. додати пісню(в кінець списку)
# 3. видалити пісню за назвою
# 4. знайти пісню за частиною назви
# 5. перемішати плейлист
# 6. вихід
# Для кожного пункту(окрім виходу) напишіть
# відповідну функцію.
# Також додатково напишіть допоміжні функції
# ● показати опції
# ● показати плейлист(фактично вже написана в
# завданні 1)
# ● отримати назву пісні від користувача,
# Додаткові вимоги
# ● регістр назви пісні немає значення, можете
# зберігати все малими літерами
# ● якщо треба показати порожній плейлист, то
# виведіть повідомлення що плейлист порожній
# ● якщо користувач хоче додати пісню яка вже є в
# плейлисту, то не додавати а вивести відповідне
# повідомлення
# ● якщо користувач хоче видалити пісню якої
# немає в плейлисту, то вивести повідомлення
# про це


def show_options():
    print("\n=== МЕНЮ ПЛЕЙЛИСТУ ===")
    print("1. Показати плейлист")
    print("2. Додати пісню")
    print("3. Видалити пісню")
    print("4. Знайти пісню")
    print("5. Перемішати плейлист")
    print("6. Вихід")


def show_playlist(playlist):
    if len(playlist) == 0:
        print("Плейлист порожній")
    else:
        print("Ваш плейлист: ")
        for song in playlist:
            print("    " + song)


def get_song():
    song = input("Введіть назву пісні: ").strip().lower()
    return song


def add_song(playlist, song):
    if song in playlist:
        print("Ця пісня вже є у плейлисті")
    else:
        playlist.append(song)
        print("Пісню додано")


def remove_song(playlist, song):
    if song in playlist:
        playlist.remove(song)
        print("Пісню видалено")
    else:
        print("Такої пісні немає у плейлисті")


def find_songs(playlist, part):
    found_songs = []

    for song in playlist:
        if part in song:
            found_songs.append(song)

    if len(found_songs) == 0:
        print("Пісень не знайдено")
    else:
        print("Знайдені пісні: ")
        show_playlist(found_songs)


def shuffle_playlist(playlist):
    """Перемішує плейлист на місці."""
    random.shuffle(playlist)
    print("Плейлист перемішано")


playlist = []

while True:
    show_options()
    choice = input("Оберіть опцію: ").strip()

    if choice == "1":
        show_playlist(playlist)

    elif choice == "2":
        song = get_song()
        add_song(playlist, song)

    elif choice == "3":
        song = get_song()
        remove_song(playlist, song)

    elif choice == "4":
        part = input("Введіть частину назви пісні: ").strip().lower()
        find_songs(playlist, part)

    elif choice == "5":
        shuffle_playlist(playlist)

    elif choice == "6":
        print("Вихід з програми")
        break

    else:
        print("Неправильна опція. Спробуйте ще раз.")
