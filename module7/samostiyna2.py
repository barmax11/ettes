# Завдання 1
# Напишіть програму менеджера витрат
# Функціонал:
# 1. показати всі витрати(лише числа)
# 2. додати нову витрату
# 3. показати найбільшу витрату
# 4. показати відсоток витрат більших за певне
# число
# 5. вихід
# Для кожного пункту(окрім виходу) напишіть
# відповідну функцію.
# Також додатково напишіть допоміжні функції
# ● показати опції
# ● отримати додатне число від користувач


def menu():
    print("\n1. показати всі витрати(лише числа)")
    print("2. додати нову витрату")
    print("3. показати найбільшу витрату")
    print("4. показати відсоток витрат більших за певне число")
    print("5. вихід")


def costs():
    if len(expenses) == 0:
        print("Список витрат порожній")
        return

    print(expenses)


expenses = []


def add_costs():
    cost = input("Введіть витрату :")

    if cost.isdigit():
        expenses.append(int(cost))
        print("Витрату додано")
    else:
        print("Введіть тільки число")


def largest_expense():
    if len(expenses) == 0:
        print("Список витрат порожній")
        return

    print(max(expenses))


def rate_cost():
    larger = int(input("Введіть число для порівняння :"))

    if len(expenses) == 0:
        print("Список витрат порожній")
        return

    count = 0

    for cost in expenses:
        if cost > larger:
            count += 1

    percentage = count / len(expenses) * 100

    print(f"Відсоток витрат: {percentage} %")


while True:
    menu()

    choice = input("Введіть дію :")

    if choice == "1":
        costs()

    elif choice == "2":
        add_costs()

    elif choice == "3":
        largest_expense()

    elif choice == "4":
        rate_cost()

    elif choice == "5":
        print("Програму завершено")
        break

    else:
        print("Неправильний вибір")
