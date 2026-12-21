from view_gui import show_text, get_input, forget_clicks

#入力キーと移動方向 (行の増分, 列の増分)
KEYS = {"w": (-1, 0), "s": (1, 0), "a": (0, -1), "d": (0, 1)}

#操作の説明 (盤面の下に出す。元の input の案内文と同じ内容)
HELP = "w:上 s:下 a:左 d:右 wa:斜め Enter:決定 / 壁:マスの間をクリック / Esc:終了"

#人間の手を、ウィンドウへのキー入力とクリックで受け取る。次のどれかを返す
#  ("move", 移動先のマス) / ("wall", 壁) / None (Esc または q と Enter で終了)
#
#元の human と同じ分け方: 「Xの番」・打っている文字・「その手は指せません」は、
#この関数が show_text で盤面の下に出す。盤面そのものは game.py が描く。
#
#移動はキーボード、壁はマウスのクリックで指す
#  w a s d      移動 (相手が隣なら自動で飛び越す)
#  wa のように2文字   斜め (相手を飛び越せないときの斜め移動)
#  Enter        決定 (移動のとき)
#  BackSpace    1文字消す
#  マスの間をクリック   壁を置く。クリックした場所で、横壁か縦壁かが決まる
#                      (置けるとわかったら、すぐ置かれる)
#  Esc (または q と Enter)   終了
#
#w だけ押したらすぐ動く、にはしていない。"w" のあとに "a" を足して "wa" (斜め) に
#したいことがあるので、移動はいつも Enter で決定する決まりにしている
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
