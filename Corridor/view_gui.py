# 画面表示と入力を扱う。
import time
from graphics import GraphWin, Rectangle, Circle, Text, Point, update, GraphicsError
from rules import SIZE


# 画面レイアウト

#marginなどあまりに抽象度が高すぎるものは何のかを書いて
CELL_SIZE= 50    #例えばCELLだと、マスということしかわかんない。マスの何かまでわかるように
GAP_CELL = 12
BOARD_MARGIN = 30                   # ウィンドウの端から盤面までの余白
CELL_PITCH = CELL_SIZE + GAP_CELL   # となりのマスの左上までの間隔
WALL_HIT_RANGE = 12
BOARD_SIZE = SIZE * CELL_SIZE + (SIZE - 1) * GAP_CELL
STATUS_HEIGHT = 105                 # 盤面の下の、文字(手番・残りの壁など)を出す場所の高さ
WIDTH = BOARD_MARGIN * 2 + BOARD_SIZE
HEIGHT = BOARD_MARGIN + BOARD_SIZE + STATUS_HEIGHT
STATUS_ROWS = [(22, 18), (49, 14), (74, 14), (96, 9)]    #(下端からのオフセット,フォントサイズ)

BG_COLOR = "#f3ead8"
CELL_COLOR = "#c8a36a"
WALL_COLOR = "#4a2c10"
PAWN_COLORS = ["#d64545", "#2f6fd6"]

LABEL_SIZE = 12                 
LABEL_COLOR = "black"          
PAWN_SIZE_RATIO = 0.38          # 駒(円)の半径が、マスの一辺の何倍か (0.5 でマスいっぱい)
PAWN_RADIUS = CELL_SIZE * PAWN_SIZE_RATIO    # 駒(円)の半径
PAWN_LABEL_SIZE = 16            # 駒の中の文字 (X / O) の大きさ
PAWN_LABEL_COLOR = "white"      
INPUT_POLL_INTERVAL = 0.01      # 入力を待つとき、何秒ごとに調べ直すか


# ウィンドウと描画状態
win = GraphWin("コリドール", WIDTH, HEIGHT, autoflush=False)    #autoflush -> 描画内容をすぐさま変更するのではなく、ある地点で纏めて更新する
                                                                #Graphwinクラス,イニシャライズ時に描画
win.setBackground(BG_COLOR)
items = []
texts = {}


def cell_start(i):
    return BOARD_MARGIN + i * CELL_PITCH


def add_rect(x1, y1, x2, y2, color):
    rect = Rectangle(Point(x1, y1), Point(x2, y2))
    rect.setFill(color)
    rect.setOutline(color)
    rect.draw(win)
    items.append(rect)

def add_text(x, y, text, size=LABEL_SIZE, color=LABEL_COLOR):    #マジックナンバー
    label = Text(Point(x, y), text)
    label.setSize(size)
    label.setTextColor(color)
    label.draw(win)
    items.append(label)

def add_circle(cx, cy, radius, color):
    circle = Circle(Point(cx, cy), radius)
    circle.setFill(color)
    circle.setOutline(color)
    circle.draw(win)
    items.append(circle)


def draw_cells():
    for r in range(SIZE):
        for c in range(SIZE):
            x = cell_start(c)
            y = cell_start(r)
            add_rect(x, y, x + CELL_SIZE, y + CELL_SIZE, CELL_COLOR)


def draw_labels():
    for i in range(SIZE):
        add_text(cell_start(i) + CELL_SIZE / 2, BOARD_MARGIN / 2, str(i))
        add_text(BOARD_MARGIN / 2, cell_start(i) + CELL_SIZE / 2, str(i))


def draw_walls(s):
    for r, c, d in s.walls:
        if d == 'H':
            x1 = cell_start(c)
            y1 = cell_start(r) + CELL_SIZE
            x2 = x1 + CELL_SIZE * 2 + GAP_CELL
            y2 = y1 + GAP_CELL
        else:
            x1 = cell_start(c) + CELL_SIZE
            y1 = cell_start(r)
            x2 = x1 + GAP_CELL
            y2 = y1 + CELL_SIZE * 2 + GAP_CELL
        add_rect(x1, y1, x2, y2, WALL_COLOR)


def draw_pawns(s):
    for p in range(2):
        r, c = s.pawns[p]
        cx = cell_start(c) + CELL_SIZE / 2
        cy = cell_start(r) + CELL_SIZE / 2
        circle = Circle(Point(cx, cy), CELL_SIZE * 0.38)    #put_circleクラスないのはなぜ => Circleクラスはgraphics.py内にあった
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


def show_text(row, text):    #row :STATUS_ROWS の何番目かを表す (0:手番・勝者  1:残りの壁  2:入力中の文字  3:操作の説明)    
    if row in texts:         #盤面のマスの行 (r) とは別のもの
        texts[row].undraw()
    offset, size = STATUS_ROWS[row]
    y = BOARD_MARGIN + BOARD_SIZE + offset
    label = Text(Point(WIDTH / 2, y), text)
    label.setSize(size)
    label.draw(win)
    texts[row] = label
    update()


# マウス位置を壁の座標に変換する。
def position_to_wall(position):
    x, y = position
    first = BOARD_MARGIN + CELL_SIZE + GAP_CELL / 2
    r = round((y - first) / CELL_PITCH)
    c = round((x - first) / CELL_PITCH)
    dy = abs(y - (first + r * CELL_PITCH))
    dx = abs(x - (first + c * CELL_PITCH))
    if dy <= dx and dy <= WALL_HIT_RANGE:
        return (r, c, 'H')
    if dx < dy and dx <= WALL_HIT_RANGE:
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
            return "Click", (point.getX(), point.getY())	#名前と機能がずれるか？click_to_wallに渡すと。クリック判定と座標返すほうが直感的か
        time.sleep(INPUT_POLL_INTERVAL)

def forget_clicks():
    win.checkMouse()	

def get_key():
    while True:
        key, position = get_input()
        if key != "Click":
            return key

def wait_key():
    get_key()
