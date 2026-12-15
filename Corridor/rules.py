SIZE = 9                    #盤面のサイズ,正方形の一辺長
START = [(SIZE - 1, SIZE // 2), (0, SIZE // 2)]    #初期位置
DIRS = [(-1, 0), (1, 0), (0, -1), (0, 1)]    #上下左右 (行の増分, 列の増分)
GOAL_ROWS = [0, SIZE - 1]    #駒0と駒1のゴール行 (相手の初期位置の行)

class State:
    def __init__(self):
        self.pawns = list(START)

    #駒p(0か1)が移動できるマスの一覧
    def legal_moves(self, p):
        r, c = self.pawns[p]
        moves = []
        for dr, dc in DIRS:
            nr, nc = r + dr, c + dc
            inside = 0 <= nr < SIZE and 0 <= nc < SIZE
            if inside and (nr, nc) not in self.pawns:    #盤外と相手の駒がいるマスは不可
                moves.append((nr, nc))
        return moves

    #駒pをtoへ動かす。動かせたらTrue、不正な手ならFalse
    def move(self, p, to):
        if to not in self.legal_moves(p):
            return False
        self.pawns[p] = to
        return True

    #勝った駒の番号(0か1)を返す。まだ決まっていなければNone
    def winner(self):
        for p in range(2):
            if self.pawns[p][0] == GOAL_ROWS[p]:
                return p
        return None
