# Завдання 1
# Напишіть функцію, яка формує короткий опис товару
# для інтернет-магазину.
# Параметри:
# ● str – назва товару
# ● float – ціна товару
# ● str – валюта, за замовчуванням грн
# ● bool – чи є в наявності, за замовчуванням True

# def describe_product(name: str, price: float, currency="грн", available=True):
#     print(f"Товар: {name}")
#     print(f"Ціна: {price} {currency}")
#
#     if available:
#         print("Наявність: є в наявності")
#     else:
#         print("Наявність: немає в наявності")
#
# describe_product("ноутбук", 25000)
# describe_product("ноутбук", 25000, "грн", True)
# describe_product(
#     name="ноутбук",
#     price=25000,
#     available=True,
#     currency="грн"
# )
# print()
# describe_product("лампа", 21.50, "usd",False)
# describe_product(
#     name="лампа",
#     price=21.50,
#     available=False,
#     currency="usd"
# )

# Завдання 2
# Напишіть функцію для оформлення замовлення в
# кав'ярні.
# Параметри:
# ● str – назва напою
# ● str – розмір, один з малий, середній великий
# ● str – вид молока(звичайне, вівсяне, мигдальне) або
# без молока, за замовчуванням без молока
# ● int – кількість ложок цукру, якщо 0 то пишіть без
# цукру, інакше {num} ложок цукру
# ● bool – з собою чи в закладі, за замовчуванням False


# def order(
#     name: str,
#     size: str,
#     milk: str = "без молока",
#     sugar: int = 0,
#     takeaway: bool = False,
# ) -> None:
#     print(name)
#     print(f"{size} розмір")
#
#     if sugar == 0:
#         print(f"{milk}, без цукру")
#     else:
#         print(f"{milk}, {sugar} ложки цукру")
#
#     if takeaway:
#         print("з собою")
#     else:
#         print("в закладі")
#
#
# order("лате", "середній", "вівсяне", 2, "з собою")
#
# print()
#
# order("капучино", "великий")

# Завдання 3
# Напишіть функцію, яка повертає список речей для
# подорожі.
# Параметри:
# ● int – кількість днів
# ● str – пора року, за замовчуванням літо
# ● list – список необхідних речей, за замовчуванням
# паспорт, зарядка, гроші
# ● list – список додаткових речей, за замовчуванням
# порожній список
# Результат: список з усіма необхідними речами
# Логіка:
# ● мають бути усі необхідні речі
# ● якщо надворі літо, взяти сонцезахисний крем та
# окуляри
# ● якщо надворі зима, взяти шапку та рукавиці
# ● якщо надворі осінь, взяти дощовик
# ● якщо поїздка більше ніж на тиждень, взяти
# додатковий одяг
# ● якщо ще немає, додати додаткові речі
# Відтестуйте цю функцію з різними наборами
# параметрів та переконайтесь що вона не змінює списки
# які ви передаєте як параметри


def list_of_journey(
    days: int, season: str = "літо", necessary: list = None, additional: list = None
):
    if necessary is None:
        necessary = ["паспорт", "зарядка", "гроші"]

    if additional is None:
        additional = []

    things = necessary + additional

    if season == "зима":
        things.append("куртка")
        things.append("шапка")
        things.append("рукавиці")
    elif season == "літо":
        things.append("сонце захисні окуляри")
        things.append("сонце захисний крем")
    elif season == "осінь":
        things.append("дощовик")

    if days >= 7:
        things.append("додатковий одяг")

    return things


result = list_of_journey(10, "зима", additional=["книга", "навушники"])

print(result)

result1 = list_of_journey(30, "осінь", additional=["ніц"])

print(result1)
