# Завдання 1
# Напишіть гру «Wordy». Є загадане комп’ютером
# слово з 5-ти літер, здача користувача вгадати його.
# Користувач по черзі вводить свої варіанти відповіді
# після чого показується статистика:
# ● скільки літер правильні і стоять в правильному
# місці
# ● скільки літер правильні, але стоять в
# неправильному місці
# Гра продовжується поки користувач не вгадає слово,
# або не введе END(в цьому випадку показати загадане
# слово. Приклад вибору випадкового слова

import random

# список з варіантами слів
words = [
    "кавун",
    "слива",
    "лимон",
    "книга",
    "ручка",
    "екран",
]

# вибіп випадково слова зі списку
secret_word = random.choice(words)

display_word = ["_"] * 5

while True:
    print("\nЗагадане слово:", " ".join(display_word))

    user_word = input("Введіть слово :").lower()

    if user_word == "end":
        print(secret_word)
        break

    if len(user_word) != 5:
        print("Слово має бути з 5 букв")
        continue

    correct_positions = 0
    wrong_positions = 0

    used_letter = list(secret_word)

    for i in range(5):
        if user_word[i] == secret_word[i]:
            correct_positions += 1
            used_letter[i] = ""

            display_word[i] = secret_word[i]

    for i in range(5):
        if user_word[i] in used_letter:
            wrong_positions += 1
            used_letter.remove(user_word[i])

    print(f"Правильна позиція: {correct_positions}")
    print(f"Правильна літера, неправильна позиція: {wrong_positions}")

    if user_word == secret_word:
        print("Вітаю вгадав слово")
        break
