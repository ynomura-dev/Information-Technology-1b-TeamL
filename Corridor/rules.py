SIZE = 9                    #盤面のサイズ,正方形の一辺長
START = [(SIZE - 1, SIZE // 2), (0, SIZE // 2)]    #初期位置
DIRS = [(-1, 0), (1, 0), (0, -1), (0, 1)]    #上下左右 (行の増分, 列の増分)
GOAL_ROWS = [0, SIZE - 1]    #駒0と駒1のゴール行 (相手の初期位置の行)
WALLS_PER_PLAYER = 10    #各自の壁の枚数

#壁は (r, c, 向き) で表す。r, c は 0〜SIZE-2
#  'H' 横壁: 行rと行r+1の間、列cとc+1の2マス分をふさぐ
#  'V' 縦壁: 列cと列c+1の間、行rとr+1の2マス分をふさぐ

class State:
    def __init__(self):
        self.pawns = list(START)
        self.walls = set()
        self.walls_left = [WALLS_PER_PLAYER, WALLS_PER_PLAYER]

    #(r, c)から(nr, nc)への1マス移動が壁でふさがれているか
    def blocked(self, r, c, nr, nc):
        if nc == c:    #上下の移動: 上のマスの行を基準に、左右どちらの横壁でもふさがる
            top = min(r, nr)
            return (top, c, 'H') in self.walls or (top, c - 1, 'H') in self.walls
        left = min(c, nc)    #左右の移動
        return (r, left, 'V') in self.walls or (r - 1, left, 'V') in self.walls

    #駒p(0か1)が移動できるマスの一覧
    #相手の駒が隣にいるときは飛び越し (正面が壁・盤端なら斜め) も含む
    def legal_moves(self, p):
        r, c = self.pawns[p]
        opp = self.pawns[1 - p]
        moves = []
        for dr, dc in DIRS:
            nr, nc = r + dr, c + dc
            if not self.can_step(r, c, nr, nc):    #盤外・壁の向こうは不可
                continue
            if (nr, nc) != opp:
                moves.append((nr, nc))
                continue
            #隣が相手の駒: 正面に飛び越す。できなければ相手の左右のマスへ斜めに
            if self.can_step(nr, nc, nr + dr, nc + dc):
                moves.append((nr + dr, nc + dc))
            else:
                for pr, pc in DIRS:
                    if pr * dr + pc * dc == 0 and self.can_step(nr, nc, nr + pr, nc + pc):
                        moves.append((nr + pr, nc + pc))
        return moves

    #(r, c)から隣の(nr, nc)へ、盤内で壁にふさがれず進めるか (駒は考えない)
    def can_step(self, r, c, nr, nc):
        return 0 <= nr < SIZE and 0 <= nc < SIZE and not self.blocked(r, c, nr, nc)

    #駒pをtoへ動かす。動かせたらTrue、不正な手ならFalse
    def move(self, p, to):
        if to not in self.legal_moves(p):
            return False
        self.pawns[p] = to
        return True

    #駒pが壁wallを置けるか (盤内・残り枚数・重なり・交差)
    def can_place_wall(self, p, wall):
        r, c, d = wall
        if d not in ('H', 'V') or not (0 <= r <= SIZE - 2 and 0 <= c <= SIZE - 2):
            return False
        if self.walls_left[p] <= 0 or wall in self.walls:
            return False
        if d == 'H':
            cross = (r, c, 'V')
            overlap = [(r, c - 1, 'H'), (r, c + 1, 'H')]
        else:
            cross = (r, c, 'H')
            overlap = [(r - 1, c, 'V'), (r + 1, c, 'V')]
        if cross in self.walls or any(w in self.walls for w in overlap):
            return False
        #置いたあとも両者にゴールへの道が残ること
        self.walls.add(wall)
        ok = self.has_path(0) and self.has_path(1)
        self.walls.remove(wall)
        return ok

    #駒pのゴール行へ壁を避けて行く道があるか (幅優先探索。相手の駒は無視する)
    def has_path(self, p):
        start = self.pawns[p]
        seen = {start}
        queue = [start]
        while queue:
            r, c = queue.pop(0)
            if r == GOAL_ROWS[p]:
                return True
            for dr, dc in DIRS:
                nr, nc = r + dr, c + dc
                if (0 <= nr < SIZE and 0 <= nc < SIZE and (nr, nc) not in seen
                        and not self.blocked(r, c, nr, nc)):
                    seen.add((nr, nc))
                    queue.append((nr, nc))
        return False

    #駒pが壁wallを置く。置けたらTrue、不正ならFalse
    def place_wall(self, p, wall):
        if not self.can_place_wall(p, wall):
            return False
        self.walls.add(wall)
        self.walls_left[p] -= 1
        return True

    #勝った駒の番号(0か1)を返す。まだ決まっていなければNone
    def winner(self):
        for p in range(2):
            if self.pawns[p][0] == GOAL_ROWS[p]:
                return p
        return None
