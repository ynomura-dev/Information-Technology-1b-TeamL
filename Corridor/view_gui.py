# 画面表示と入力を扱う。
import time
from graphics import GraphWin, Rectangle, Circle, Text, Point, update, GraphicsError
from rules import SIZE


# 画面レイアウト

#marginなどあまりに抽象度が高すぎるものは何のかを書いて
CELL = 50    #例えばCELLだと、マスということしかわかんない。マスの何かまでわかるように
GAP = 12
MARGIN = 30
PITCH = CELL + GAP
HIT = 12
BOARD_SIZE = SIZE * CELL + (SIZE - 1) * GAP
STATUS_HEIGHT = 105
WIDTH = MARGIN * 2 + BOARD_SIZE
HEIGHT = MARGIN + BOARD_SIZE + STATUS_HEIGHT
STATUS_ROWS = [(22, 18), (49, 14), (74, 14), (96, 9)]    #(下端からのオフセット,フォントサイズ)

BG_COLOR = "#f3ead8"
CELL_COLOR = "#c8a36a"
WALL_COLOR = "#4a2c10"
PAWN_COLORS = ["#d64545", "#2f6fd6"]


# ウィンドウと描画状態
win = GraphWin("コリドール", WIDTH, HEIGHT, autoflush=False)    #autoflush -> 描画内容をすぐさま変更するのではなく、ある地点で纏めて更新する
                                                                #Graphwinクラス,イニシャライズ時に描画
win.setBackground(BG_COLOR)
items = []
texts = {}


def cell_x(c):    #同じ処理を分けて書いた？あとcell_xの何を返すの
    return MARGIN + c * PITCH

def cell_y(r):
    return MARGIN + r * PITCH


def add_rect(x1, y1, x2, y2, color):
    rect = Rectangle(Point(x1, y1), Point(x2, y2))
    rect.setFill(color)
    rect.setOutline(color)
    rect.draw(win)
    items.append(rect)

def add_text(x, y, text, size=12, color="black"):    #マジックナンバー
    label = Text(Point(x, y), text)
    label.setSize(size)
    label.setTextColor(color)
    label.draw(win)
    items.append(label)


def draw_cells():
    for r in range(SIZE):
        for c in range(SIZE):
            x = cell_x(c)
            y = cell_y(r)
            add_rect(x, y, x + CELL, y + CELL, CELL_COLOR)


def draw_labels():
    for i in range(SIZE):
        add_text(cell_x(i) + CELL / 2, MARGIN / 2, str(i))
        add_text(MARGIN / 2, cell_y(i) + CELL / 2, str(i))


def draw_walls(s):
    for r, c, d in s.walls:
        if d == 'H':
            x1 = cell_x(c)
            y1 = cell_y(r) + CELL
            x2 = x1 + CELL * 2 + GAP
            y2 = y1 + GAP
        else:
            x1 = cell_x(c) + CELL
            y1 = cell_y(r)
            x2 = x1 + GAP
            y2 = y1 + CELL * 2 + GAP
        add_rect(x1, y1, x2, y2, WALL_COLOR)


def draw_pawns(s):
    for p in range(2):
        r, c = s.pawns[p]
        cx = cell_x(c) + CELL / 2
        cy = cell_y(r) + CELL / 2
        circle = Circle(Point(cx, cy), CELL * 0.38)    #put_circleクラスないのはなぜ
        circle.setFill(PAWN_COLORS[p])
        circle.setOutline(PAWN_COLORS[p])
        circle.draw(win)
        items.append(circle)
        add_text(cx, cy, "XO"[p], 16, "white")


def draw_board(s):
    for item in items:
        item.undraw()
    items.clear()

    # 描画順に重ねる。
    draw_cells()
    draw_labels()
    draw_walls(s)
    draw_pawns(s)
    update()


def show_text(row, text):    #rowって何かを書く
    if row in texts:
        texts[row].undraw()
    offset, size = STATUS_ROWS[row]
    y = MARGIN + BOARD_SIZE + offset
    label = Text(Point(WIDTH / 2, y), text)
    label.setSize(size)
    label.draw(win)
    texts[row] = label
    update()


# マウス位置を壁の座標に変換する。
def click_to_wall(point):
    first = MARGIN + CELL + GAP / 2
    r = round((point.getY() - first) / PITCH)
    c = round((point.getX() - first) / PITCH)
    dy = abs(point.getY() - (first + r * PITCH))
    dx = abs(point.getX() - (first + c * PITCH))
    if dy <= dx and dy <= HIT:
        return (r, c, 'H')
    if dx < dy and dx <= HIT:
        return (r, c, 'V')
    return None

def get_input():
    while True:
        try:
            key = win.checkKey()
            if key != "":
                return key, None
            point = win.checkMouse()
        except GraphicsError:
            return "Escape", None
        if point is not None:
            return "Click", click_to_wall(point)	#名前と機能がずれるか？click_to_wallに渡すと。クリック判定と座標返すほうが直感的か
        time.sleep(0.01)

def forget_clicks():
    win.checkMouse()	

def get_key():
    while True:
        key, wall = get_input()
        if key != "Click":
            return key

def wait_key():
    get_key()
