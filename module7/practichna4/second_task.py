from string_utils import remove_symbols, count_vowels, is_palindrome


def analyze_text(text: str):
    text = remove_symbols(text)

    vowels_count = count_vowels(text)

    palindrome = is_palindrome(text.lower())

    print(
        f"Очищений текст: {text}\n кількість голосних: {vowels_count}\n чи є паліндром: {palindrome}"
    )


user_text = input("Введіть текст: ")
analyze_text(user_text)
