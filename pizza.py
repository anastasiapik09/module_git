pizzas = {"Маргарита": 150, "Пепероні": 180, "Чотири сири": 200}

orders = {}

while True:
    print("\n========== МЕНЮ ==========")
    print("1. Вибрати піцу")
    print("2. Вихід")
    print("3. Показати все замовлення")

    print("\nНаші піци:")
    for pizza_name in pizzas:
        print(pizza_name, "-", pizzas[pizza_name], "грн")

    choice = input("Ваш вибір: ")

    if choice == "1":
        pizza_name = input("Введіть назву піци: ")

        if pizza_name not in pizzas:
            print("Такої піци немає в меню")
            continue

        quantity_text = input("Введіть кількість: ")

        if not quantity_text.isdigit():
            print("Кількість має бути невід'ємним цілим числом")
            continue

        quantity = int(quantity_text)

        if quantity == 0:
            print("Кількість має бути більше 0")
            continue

        total_quantity = sum(orders.values())

        if total_quantity + quantity > 15:
            print("Не можна замовити більше 15 піц")
            continue

        if pizza_name in orders:
            orders[pizza_name] += quantity
        else:
            orders[pizza_name] = quantity

        print(f"Замовлено {pizza_name}, {quantity} шт")

    elif choice == "2":
        print("Дякуємо за замовлення!")
        break

    elif choice == "3":
        print("\n===== ВАШЕ ЗАМОВЛЕННЯ =====")
        print("Піца          Кількість    Вартість")
        print("------------")

        total = 0

        for pizza_name in orders:
            quantity = orders[pizza_name]
            price = pizzas[pizza_name]
            cost = quantity * price

            total += cost

            print(pizza_name, quantity, cost, "грн")

        print("-----------------")
        print("Загальна вартість:", total, "грн")
        print("================")
        print("Дякуємо за замовлення!")

    else:
        print("Неправильний вибір!")
