SIZE = 9                    #盤面のサイズ,正方形の一辺長
START = [(SIZE - 1, SIZE // 2), (0, SIZE // 2)]    #初期位置
<<<<<<< HEAD
DIRS = [(-1, 0), (1, 0), (0, -1), (0, 1)]    #上下左右 (行の増分, 列の増分)
=======
>>>>>>> 08032db09c071cfb3bfbe4b750fb8e13cd43be815b68e5ab95a13e91897744b1

class State:
    def __init__(self):
        self.pawns = list(START)
<<<<<<< HEAD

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
=======
>>>>>>> 08032db09c071cfb3bfbe4b750fb8e13cd43be815b68e5ab95a13e91897744b1
