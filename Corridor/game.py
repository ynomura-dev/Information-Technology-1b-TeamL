from rules import State
<<<<<<< HEAD
from view import print_board

#手番を回す。players[p](state, p) は駒pの手を返す関数
#  ("move", 移動先) / ("wall", 壁) / None (終了)
def play(players):
    s = State()
    turn = 0
    while True:
        print_board(s)
        print(f"残りの壁  X:{s.walls_left[0]}  O:{s.walls_left[1]}")
=======
from ui import UI

#手番を回す。players[p](state, p) は駒pの手を返す関数
#  ("move", 移動先) / ("wall", 壁) / None (終了)
def play(players, ui: UI):
    s = State()
    turn = 0
    while True:
        ui.draw_board(s)
        ui.show_text(1, f"残りの壁  X:{s.walls_left[0]}  O:{s.walls_left[1]}")
>>>>>>> 6756a528b97fc8c55ed50aad3adab058f8420a4821d551d577b15d24a312cb03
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
<<<<<<< HEAD
            print_board(s)
            print(f"{'XO'[w]}の勝ち!")
            break
        turn = 1 - turn
        return turn
=======
            ui.draw_board(s)
            ui.show_text(0, f"{'XO'[w]}の勝ち!")
            ui.show_text(2, "何かキーを押すと終了します")
            ui.show_text(3, "")
            ui.wait_key()
            break
        turn = 1 - turn
>>>>>>> 6756a528b97fc8c55ed50aad3adab058f8420a4821d551d577b15d24a312cb03
