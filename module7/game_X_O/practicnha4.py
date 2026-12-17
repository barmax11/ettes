def get_game_field() -> list[list[str]]:
    """
    Створює і повертає ігрове поле розміром 3x3.

    Кожен рядок поля є списком із трьох елементів.
    Кожен елемент містить "X", "O" або "".

    Параметри:
        Немає.

    Повертає:
        list[list[str]]: Ігрове поле 3x3.
    """
    field = [["X", "O", ""], ["", "X", ""], ["O", "", "X"]]
    return field


def make_move(field: list[list[str]], player: str) -> None:
    """
    Дозволяє гравцеві зробити хід на ігровому полі.

    Запитує індекси рядка та стовпчика.
    Перевіряє правильність введених індексів.
    Якщо клітинка зайнята, повторно запитує координати.

    Параметри:
        field (list[list[str]]): Ігрове поле.
        player (str): Символ поточного гравця ("X" або "O").

    Повертає:
        None.
    """

    while True:
        row = int(input("Введіть номер рядка :"))
        column = int(input("Введіть номер стовпчика :"))

        if 0 <= row < 3 and 0 <= column < 3:
            if field[row][column] == "":
                field[row][column] = player
                break

            else:
                print("Ця клітинка вже зайнята")
                continue

        else:
            print("Неправильні координати")
            continue


def print_game_field(field: list[list[str]]) -> None:
    for row in field:
        print(" | ".join(row))
