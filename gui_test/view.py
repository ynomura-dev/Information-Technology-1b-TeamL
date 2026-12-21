from rules import SIZE

#盤面を表示
#マスの間に1文字ぶんの隙間を作り、そこに壁を描く (縦壁は|、横壁は-)
def print_board(s):
    w = s.walls
    for r in range(SIZE):
        line = ""
        for c in range(SIZE):
            if (r, c) == s.pawns[0]:
                line += "X"
            elif (r, c) == s.pawns[1]:
                line += "O"
            else:
                line += "."
            if c < SIZE - 1:
                line += "|" if (r, c, 'V') in w or (r - 1, c, 'V') in w else " "
        print(line)

        if r < SIZE - 1:    #行rと行r+1の間
            line = ""
            for c in range(SIZE):
                line += "-" if (r, c, 'H') in w or (r, c - 1, 'H') in w else " "
                if c < SIZE - 1:
                    if (r, c, 'H') in w:
                        line += "-"
                    elif (r, c, 'V') in w:
                        line += "|"
                    else:
                        line += " "
            print(line)