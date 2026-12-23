# Завдання 1
# Напишіть власний модуль string_utils.py з наступними
# функціями:
# ● Видалення знаків пунктуації з рядка: ,.?!;:
# ● Підрахунок кількості голосних у рядку
# ● Перевірка чи є рядок паліндромом(читається
# однаково задом наперед)
# Додатково у файлі string_utils.py напишіть код
# перевірки роботи функцій: користувач вводить назву
# функції та рядок, потрібно вивести результат.
# Ця перевірка не повинна запускатись при імпорті в
# іншому файл


def remove_symbols(text: str) -> str:
    symbols = ",.?!;:"

    for char in symbols:
        text = text.replace(char, "")

    return text


def count_vowels(text: str) -> int:
    vowels = "аіуеяоїюєи"

    count = 0

    for letter in text.lower():
        if letter in vowels:
            count += 1

    return count


def is_palindrome(text: str) -> bool:
    if text == text[::-1]:
        return True
    else:
        return False


def main():
    while True:
        print("1. Видалити пунктуацію")
        print("2. Порахувати голосні")
        print("3. Перевірити паліндром")
        print("4. Вихід")

        choice = input("Оберіть функцію: ")
        text = input("Введіть рядок: ")

        if choice == "1":
            print(remove_symbols(text))
            break
        elif choice == "2":
            print(count_vowels(text))
            break
        elif choice == "3":
            if is_palindrome(text):
                print("Це паліндром")
            else:
                print("Це не паліндром")
            break
        elif choice == "4":
            break
        else:
            print("Неправильний вибір")


if __name__ == "__main__":
    main()
