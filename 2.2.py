if __name__ == "__main__":

    tic_tac_toe_board = [
        ['X', 'O', 'X'],
        [' ', 'X', 'O'],
        ['O', ' ', 'X']
    ]

    for row in tic_tac_toe_board:          # iterujemy po każdym wierszu
        for cell in row:                   # iterujemy po każdej komórce w wierszu
            print(cell, end=" ")           # drukujemy zawartość komórki, a następnie spację
        print()                            # po każdym wierszu przechodzimy do nowej linii