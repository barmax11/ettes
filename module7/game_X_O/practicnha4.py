import random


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
    field = [["", "", ""], ["", "", ""], ["", "", ""]]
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
        row = int(input("Введіть номер рядка :")) - 1
        column = int(input("Введіть номер стовпчика :")) - 1

        if row < 0 or row >= 3:
            print("Неправильні координати рядка")
            continue

        if column < 0 or column >= 3:
            print("Неправильні координати стовпчика")
            continue

        if field[row][column] == "":
            field[row][column] = player
            break

        print("Ця клітинка вже зайнята")


def check_winner(field: list[list[str]]) -> str:
    """
    Перевіряє, чи є переможець у грі.

    Перевіряє всі рядки, стовпчики та діагоналі.
    Якщо знаходить три однакові символи, повертає переможця.

    Параметри:
        field (list[list[str]]): Ігрове поле.

    Повертає:
        str: Символ переможця ("X" або "O"), або "" якщо переможця немає.
    """
    if field[0][0] == field[0][1] == field[0][2] != "":
        return field[0][0]

    elif field[1][0] == field[1][1] == field[1][2] != "":
        return field[1][0]

    elif field[2][0] == field[2][1] == field[2][2] != "":
        return field[2][0]

    elif field[0][0] == field[1][0] == field[2][0] != "":
        return field[0][0]

    elif field[0][1] == field[1][1] == field[2][1] != "":
        return field[0][1]

    elif field[0][2] == field[1][2] == field[2][2] != "":
        return field[0][2]

    elif field[0][0] == field[1][1] == field[2][2] != "":
        return field[0][0]

    elif field[0][2] == field[1][1] == field[2][0] != "":
        return field[0][2]

    return ""


def computer_move(field: list[list[str]]) -> None:
    """
    Виконує випадковий хід комп'ютера.

    Знаходить усі вільні клітинки та випадково вибирає одну.

    Параметри:
        field (list[list[str]]): Ігрове поле.

    Повертає:
        None.
    """
    empty_cells = []

    for i in range(3):
        for x in range(3):
            if field[x][i] == "":
                empty_cells.append((x, i))

    if empty_cells:
        row, column = random.choice(empty_cells)
        field[row][column] = "O"


def is_draw(field: list[list[str]]) -> bool:
    """
    Перевіряє, чи завершилася гра нічиєю.

    Перевіряє, чи залишилися на полі порожні клітинки.

    Параметри:
        field (list[list[str]]): Ігрове поле.

    Повертає:
        bool: True, якщо поле заповнене, інакше False.
    """
    for i in range(3):
        for x in range(3):
            if field[i][x] == "":
                return False

    return True


def print_game_field(field: list[list[str]]) -> None:
    """
    Виводить ігрове поле в консоль.

    Кожен рядок виводиться окремо, а клітинки розділяються символом "|".

    Параметри:
        field (list[list[str]]): Ігрове поле.

    Повертає:
        None.
    """
    for row in field:
        print(" | ".join(row))


field = get_game_field()
player = "X"

while True:
    print_game_field(field)
    make_move(field, player)

    winner = check_winner(field)

    if winner != "":
        print_game_field(field)
        print(f"Переміг гравець {winner}")
        break

    if is_draw(field):
        print_game_field(field)
        print("Нічия")
        break

    computer_move(field)

    winner = check_winner(field)

    if winner != "":
        print_game_field(field)
        print(f"Переміг гравець: {winner}")
        break
