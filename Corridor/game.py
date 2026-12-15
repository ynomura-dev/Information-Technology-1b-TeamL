from rules import State
from view import print_board

#手番を回す。players[p](state, p) は駒pの移動先を返す関数 (Noneで終了)
def play(players):
    s = State()
    turn = 0
    while True:
        print_board(s)
        to = players[turn](s, turn)
        if to is None:
            break
        s.move(turn, to)
        w = s.winner()
        if w is not None:
            print_board(s)
            print(f"{'XO'[w]}の勝ち!")
            break
        turn = 1 - turn
