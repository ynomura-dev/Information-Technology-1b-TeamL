#入力キーと移動方向 (行の増分, 列の増分)
KEYS = {"w": (-1, 0), "s": (1, 0), "a": (0, -1), "d": (0, 1)}

#人間の手を入力で受け取る。移動先のマスを返す。q または入力終了ならNone
def human(state, p):
    while True:
        try:
            key = input(f"{'XO'[p]}の番 (w:上 s:下 a:左 d:右 q:終了): ").strip().lower()
        except EOFError:
            return None
        if key == "q":
            return None
        if key in KEYS:
            r, c = state.pawns[p]
            dr, dc = KEYS[key]
            to = (r + dr, c + dc)
            if to in state.legal_moves(p):
                return to
        print("その手は指せません")
