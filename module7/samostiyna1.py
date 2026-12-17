# Завдання 1
# Напишіть функцію, яка відображає наступний текст
# “Don't compare yourself with anyone in this world…
# if you do so, you are insulting yourself.”
# Bill Gates

# def text(line1, line2, name):
#     print("“Don't compare yourself with anyone in this world…")
#     print("if you do so, you are insulting yourself.”")
#     print("\t\t\t\t\t\t\t\tBill Gates")
#
# text(
#     "“Don't compare yourself with anyone in this world…",
#     "if you do so, you are insulting yourself.”",
#                                             "Bill Gates"
# )

# Завдання 2
# Напишіть функцію, яка відображає пустий(лише межі)
# або заповнений квадрат.
# Параметри:
# ● int – довжина сторони
# ● str – символ для заповнення
# ● bool - логічна змінна(назвіть її is_full) чи квадрат має
# бути заповненим

# def square(width: int, symbol: str, is_full: bool):
#     if is_full:
#         for i in range(width):
#             for x in range(width):
#                 print(symbol, end="")
#             print()
#
#     else:
#         for i in range(width):
#             for x in range(width):
#
#                 if i == 0 or i == width - 1:
#                     print(symbol, end="")
#
#                 elif x == 0 or x == width -1:
#                     print(symbol, end="")
#
#                 else:
#                     print(" ", end="")
#
#             print()
#
#
#
#
#
# square(5, "%", False)

# Завдання 3
# У кав’ярні подають такі напої
# ● Еспресо – 60 грн
# ● Американо – 75 грн
# ● Капучино – 90 грн
# ● Латте – 100 грн
# Напишіть функцію, яка повертає вартість замовлення
# Параметри:
# ● int – кількість чашок кави
# ● str – назва кави
# Результат: int, вартість замовлення
# Напишіть також функцію яка показує меню кав’ярні
# Використовуючи ці функції напишіть програму з таким
# функціоналом
# 1. показати меню
# 2. замовити каву
# 3. вихід#
###
