def print_board(field):
    """Функционал печати поля: выводит текущее состояние с индексами."""
    print("\n    0   1   2 ")
    print("  " + "-" * 13)
    for i, row in enumerate(field):
        print(f"{i} | {' | '.join(row)} |")
        print("  " + "-" * 13)
def check_win(f, user):
    """Функция проверки завершенности игры: ищет победителя."""
    # Варианты выигрышных комбинаций (индексы)
    win_coords = [
        ((0, 0), (0, 1), (0, 2)), ((1, 0), (1, 1), (1, 2)), ((2, 0), (2, 1), (2, 2)),
        ((0, 0), (1, 0), (2, 0)), ((0, 1), (1, 1), (2, 1)), ((0, 2), (1, 2), (2, 2)),
        ((0, 0), (1, 1), (2, 2)), ((0, 2), (1, 1), (2, 0))
    ]
    for cord in win_coords:
        if all(f[r][c] == user for r, c in cord):
            return True
    return False
def ask_coords(field):
    """Проверка корректности ввода: запрашивает координаты до победного."""
    while True:
        coords = input("Ваш ход (строка и столбец через пробел): ").split()
        if len(coords) != 2:
            print(" Введите 2 числа! ")
            continue
        x, y = coords
        if not (x.isdigit() and y.isdigit()):
            print(" Введите числа! ")
            continue
        x, y = int(x), int(y)
        if not (0 <= x < 3 and 0 <= y < 3):
            print(" Координаты вне диапазона! ")
            continue
        if field[x][y] != " ":
            print(" Клетка уже занята! ")
            continue
        return x, y
# Пользовательский интерфейс и основной цикл
field = [[" "] * 3 for _ in range(3)]
count = 0
print("--- Добро пожаловать в Крестики-нолики! ---")
while True:
    print_board(field)
    # Очередность хода
    user = "X" if count % 2 == 0 else "0"
    print(f"Ходит игрок {user}")
    x, y = ask_coords(field)
    field[x][y] = user
    if check_win(field, user):
        print_board(field)
        print(f"Поздравляем! Победил игрок {user}!")
        break
    count += 1
    if count == 9:
        print_board(field)
        print("Ничья!")
        break