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

words = input("Введіть слова через пробіл :").split()

result = []

for word in words:
    result.append(f"**{word}**")

print(", ".join(result))
