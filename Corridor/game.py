from rules import State
from view_gui import draw_board, show_text, wait_key

#手番を回す。players[p](state, p) は駒pの手を返す関数
#  ("move", 移動先) / ("wall", 壁) / None (終了)
def play(players):
    s = State()
    turn = 0
    while True:
        draw_board(s)
        show_text(1, f"残りの壁  X:{s.walls_left[0]}  O:{s.walls_left[1]}")
        action = players[turn](s, turn)
        if action is None:
            break
        kind, arg = action
        if kind == "move":
            s.move(turn, arg)
        else:
            s.place_wall(turn, arg)
        w = s.winner()
        if w is not None:
            draw_board(s)
            show_text(0, f"{'XO'[w]}の勝ち!")
            show_text(2, "何かキーを押すと終了します")
            show_text(3, "")
            wait_key()    #すぐ終わるとウィンドウも閉じるので、勝敗を見られるよう、キーが押されるまで待つ
            break
        turn = 1 - turn
