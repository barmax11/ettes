# Завдання 1
# Створіть список кольорів [“black”, “yellow”, “blue”]
# ● Виведіть усі кольори(через цикл)
# ● Виведіть кольори які починаються на b
# ● Виведіть кольори де більше 5-ти літер
# ● Добавте кольори red, green, purple
# ● Зробіть усі слова в списку upper
# ● Видаліть blue
# ● Відсортуйте список в алфавітному порядку
# ● У списку що вийшов виведіть елементи у форматі:
# ○ 1. колір
# ○ 2. колір

# colors = ["black", "yellow", "blue"]
#
# for color in colors:
#     print(color)
#
# for color in colors:
#     if color[0] == "b":
#         print(color)
#
# for color in colors:
#     if len(color) > 5:
#         print(color)
#
# colors.append("red")
# colors.append("green")
# colors.append("purple")
#
# for i in range(len(colors)):
#     colors[i] = colors[i].upper()
#
# colors.remove("BLUE")
#
# colors.sort()
#
# for i in range(len(colors)):
#     print(f"{i + 1}. {colors[i]}")


# Завдання 2
# Користувач вводить слова через пропуск. Потрібно до
# кожного слова добавити ** на початку та в кінці і вивести
# результат через кому.
# Приклад: **яблуко**, **груша**, **персик**

# words = input("Введіть слова через пробіл :").split()
#
# result = []
#
# for word in words:
#     result.append(f"**{word}**")
#
# print(", ".join(result))


# вдання 3
# Є два списки:
# ● товари – ["хліб", "молоко", "сир", "яблука", "кава"]
# ● ціни – [20.5, 28.0, 120.0, 45.3, 89.9]
# Користувач вводить назву товару, якщо такого товару
# немає, повідомити про це.
# Якщо товари є, то отримати його індекс та вивести
# відповідну ціну.
# Виправіть помилку в коді

products = ["хліб", "молоко", "сир", "яблука", "кава"]
prices = [20.5, 28.0, 120.0, 45.3, 89.9]

product = input("Введіть назву товару: ")

for i in range(len(products)):
    if product == products[i]:
        price = prices[i]
        print(f"Ціна товару {product}: {price} грн")
        break
else:
    print("Такого товару немає в списку.")
