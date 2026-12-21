from view_gui import show_text, get_input, forget_clicks

#入力キーと移動方向 (行の増分, 列の増分)
KEYS = {"w": (-1, 0), "s": (1, 0), "a": (0, -1), "d": (0, 1)}

#操作の説明 (盤面の下に出す。元の input の案内文と同じ内容)
HELP = "w:上 s:下 a:左 d:右 wa:斜め Enter:決定 / 壁:マスの間をクリック / Esc:終了"

def human(state, p):
    typed = ""     #いままでに打った文字
    notice = ""    #「その手は指せません」などの知らせ
    show_text(3, HELP)    #操作の説明は、最初に1回出せばよい
    forget_clicks()       #ウィンドウを選ぶためのクリックなど、前のクリックを捨てる

    while True:
        show_text(0, f"{'XO'[p]}の番{notice}")    #1行目: 「Xの番」(知らせがあれば、そのあとにつく)
        show_text(2, f"入力: {typed}_")           #3行目: 打った文字 (_ は入力中の目印)
        key, wall = get_input()                   #キーが押されるか、クリックされるまで待つ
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
