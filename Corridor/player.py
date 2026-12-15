#入力キーと移動方向 (行の増分, 列の増分)
KEYS = {"w": (-1, 0), "s": (1, 0), "a": (0, -1), "d": (0, 1)}

#人間の手を入力で受け取る。次のどれかを返す
#  ("move", 移動先のマス) / ("wall", 壁) / None (q または入力終了)
#入力: w a s d で移動、"h 行 列" で横壁、"v 行 列" で縦壁
def human(state, p):
    while True:
        try:
            line = input(f"{'XO'[p]}の番 (w:上 s:下 a:左 d:右 / h 行 列:横壁 v 行 列:縦壁 / q:終了): ").strip().lower()
        except EOFError:
            return None
        if line == "q":
            return None
        if line in KEYS:
            r, c = state.pawns[p]
            dr, dc = KEYS[line]
            to = (r + dr, c + dc)
            if to in state.legal_moves(p):
                return ("move", to)
        parts = line.split()
        if len(parts) == 3 and parts[0] in ("h", "v") and parts[1].isdigit() and parts[2].isdigit():
            wall = (int(parts[1]), int(parts[2]), parts[0].upper())
            if state.can_place_wall(p, wall):
                return ("wall", wall)
        print("その手は指せません")
