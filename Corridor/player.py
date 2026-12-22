<<<<<<< HEAD
#入力キーと移動方向 (行の増分, 列の増分)
KEYS = {"w": (-1, 0), "s": (1, 0), "a": (0, -1), "d": (0, 1)}

#人間の手を入力で受け取る。次のどれかを返す
#  ("move", 移動先のマス) / ("wall", 壁) / None (q または入力終了)
#入力: w a s d で移動 (相手が隣なら自動で飛び越す)
#      wa のように2文字なら斜め (相手を飛び越せないときの斜め移動)
#      "h 行 列" で横壁、"v 行 列" で縦壁
def human(state, p):
    while True:
        try:
            line = input(f"{'XO'[p]}の番 (w:上 s:下 a:左 d:右 wa:斜め / h 行 列:横壁 v 行 列:縦壁 / q:終了): ").strip().lower()
        except EOFError:
            return None
        if line == "q":
            return None
        if 1 <= len(line) <= 2 and all(k in KEYS for k in line):
            r, c = state.pawns[p]
            if len(line) == 1:
                dr, dc = KEYS[line]
                to = (r + dr, c + dc)
                if to == state.pawns[1 - p]:    #隣が相手の駒なら正面へ飛び越す
                    to = (r + 2 * dr, c + 2 * dc)
            else:
                to = (r + sum(KEYS[k][0] for k in line), c + sum(KEYS[k][1] for k in line))
            if to in state.legal_moves(p):
                return ("move", to)
        parts = line.split()
        if len(parts) == 3 and parts[0] in ("h", "v") and parts[1].isdigit() and parts[2].isdigit():
            wall = (int(parts[1]), int(parts[2]), parts[0].upper())
            if state.can_place_wall(p, wall):
                return ("wall", wall)
        print("その手は指せません")
=======
from ui import UI

#入力キーと移動方向 (行の増分, 列の増分)
KEYS = {"w": (-1, 0), "s": (1, 0), "a": (0, -1), "d": (0, 1)}

#操作の説明 (盤面の下に出す。元の input の案内文と同じ内容)
HELP = "w:上 s:下 a:左 d:右 wa:斜め Enter:決定 / 壁:マスの間をクリック / Esc:終了"

def human(state, p, ui: UI):
    typed = ""     #いままでに打った文字
    notice = ""    #「その手は指せません」などの知らせ
    ui.show_text(3, HELP)
    ui.forget_clicks()

    while True:
        ui.show_text(0, f"{'XO'[p]}の番{notice}")
        ui.show_text(2, f"入力: {typed}_")
        key, wall = ui.get_input()
        notice = ""                               #知らせは1回出したら消す

        if key == "Click":                        #盤面がクリックされた → 壁
            #wall は、クリックした場所の壁 (壁の場所でなければ None)
            if wall is not None and state.can_place_wall(p, wall):    #ルール上、置ける壁なら
                return ("wall", wall)
            notice = "  その手は指せません"

        elif key in ("Return", "KP_Enter"):       #Enter が押された → 打った文字を移動に変える
            line = typed.strip()                  #前後の空白を取る
            if line == "q":
                return None

            #---- 移動 ("w" や "wa" のように、1〜2文字で、全部 w a s d のどれか) ----
            if 1 <= len(line) <= 2 and all(k in KEYS for k in line):
                r, c = state.pawns[p]             #いまいるマス (行, 列)
                if len(line) == 1:
                    dr, dc = KEYS[line]           #進む向き (行の増分, 列の増分)
                    to = (r + dr, c + dc)         #となりのマス
                    if to == state.pawns[1 - p]:  #となりが相手の駒なら、正面へ飛び越す
                        to = (r + 2 * dr, c + 2 * dc)
                else:
                    #2文字 (斜め): 2つの向きの増分を足す。例: "wa" → 上(-1,0) + 左(0,-1) = (-1,-1)
                    to = (r + sum(KEYS[k][0] for k in line), c + sum(KEYS[k][1] for k in line))
                if to in state.legal_moves(p):    #ルール上、行けるマスなら
                    return ("move", to)

            #ここまで来たら、指せない手だった → 知らせて、打ち直し
            notice = "  その手は指せません"
            typed = ""

        elif key == "BackSpace":
            typed = typed[:-1]                    #最後の1文字を除いた文字列にする
        elif key == "Escape":
            return None
        elif key == "space":
            typed = typed + " "
        elif len(key) == 1:                       #文字や数字のキー (w, a, h, 3 など)
            typed = typed + key.lower()           #大文字で打たれても小文字にそろえる
        elif key.startswith("KP_") and key[3:].isdigit():    #テンキーの数字 ("KP_3" など)　#startswith("KP_") キーの名前がKP_で始まっているか
            typed = typed + key[3:]
>>>>>>> 6756a528b97fc8c55ed50aad3adab058f8420a4821d551d577b15d24a312cb03
