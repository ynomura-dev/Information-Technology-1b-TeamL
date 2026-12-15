from rules import SIZE

#盤面を表示
def print_board(s):
    for r in range(SIZE):
        cells = []
        for c in range(SIZE):
            if (r, c) == s.pawns[0]:
                cell = "X"
            elif (r, c) == s.pawns[1]:
                cell = "O"
            else:
                cell = "."
            cells.append(cell)

        print(" ".join(cells))