from rules import State
from view import print_board

#手番を回す。players[p](state, p) は駒pの手を返す関数
#  ("move", 移動先) / ("wall", 壁) / None (終了)
def play(players):
    s = State()
    turn = 0
    while True:
        print_board(s)
        print(f"残りの壁  X:{s.walls_left[0]}  O:{s.walls_left[1]}")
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
            print_board(s)
            print(f"{'XO'[w]}の勝ち!")
            break
        turn = 1 - turn
        return turn