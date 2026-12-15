# コリドールの画面表示（graphics.py だけを使う版。ルールはまだ無し）
from graphics import *

N = 9                  # マスの数（9×9）
CELL = 50              # マスの大きさ
GAP = 10               # 溝の幅
STEP = CELL + GAP      # 隣のマスまでの距離
MARGIN = 20            # 盤の外側の余白
TOP = 30               # 文字を出すための上のスペース
WIDTH = MARGIN * 2 + STEP * N - GAP
HEIGHT = WIDTH + TOP


def cell_corner(col, row):
    """マスの左上の座標を返す"""
    return MARGIN + col * STEP, TOP + MARGIN + row * STEP


def draw_rect(win, x1, y1, x2, y2, color):
    """四角を1つ描く"""
    rect = Rectangle(Point(x1, y1), Point(x2, y2))
    rect.setFill(color)
    rect.setOutline(color)
    rect.draw(win)


def draw_board(win):
    """9×9のマスを描く"""
    for row in range(N):
        for col in range(N):
            x, y = cell_corner(col, row)
            draw_rect(win, x, y, x + CELL, y + CELL, "tan")


def draw_pawn(win, col, row, color):
    """コマを描いて返す（あとで消せるように）"""
    x, y = cell_corner(col, row)
    pawn = Circle(Point(x + CELL // 2, y + CELL // 2), 17)
    pawn.setFill(color)
    pawn.draw(win)
    return pawn


def draw_wall(win, col, row, d):
    """壁を描く。d は "h"（横）か "v"（縦）"""
    x, y = cell_corner(col, row)
    if d == "h":
        draw_rect(win, x, y + CELL, x + CELL + STEP, y + STEP, "saddlebrown")
    else:
        draw_rect(win, x + CELL, y, x + STEP, y + CELL + STEP, "saddlebrown")


def read_click(point):
    """クリックした場所を (種類, col, row) にする。種類は "cell" "h" "v" """
    x = int(point.getX()) - MARGIN
    y = int(point.getY()) - TOP - MARGIN

    col = x // STEP   # 何列目か
    rx = x % STEP     # そのマスの左端から何ドットか
    row = y // STEP   # 何行目か
    ry = y % STEP     # そのマスの上端から何ドットか
    if not (0 <= col < N and 0 <= row < N):
        return None                          # 盤の外
    if rx < CELL and ry < CELL:
        return "cell", col, row              # マスの上
    if rx < CELL and row < N - 1:
        return "h", min(col, N - 2), row     # 横の溝
    if ry < CELL and col < N - 1:
        return "v", col, min(row, N - 2)     # 縦の溝
    return None


def main():
    win = GraphWin("コリドール", WIDTH, HEIGHT)
    win.setBackground("lightgray")

    draw_board(win)
    red = draw_pawn(win, 4, 8, "red")
    draw_pawn(win, 4, 0, "blue")

    message = Text(Point(WIDTH // 2, 20), "クリックしてください")
    message.draw(win)

    while True:
        try:
            click = read_click(win.getMouse())   # クリックされるまで待つ
        except GraphicsError:
            break                                # ウィンドウを閉じたら終了
        if click is None:
            continue

        kind, col, row = click
        if kind == "cell":       # ← 移動のルールはここに書く
            red.undraw()         # 古いコマを消して
            red = draw_pawn(win, col, row, "red")   # 新しい場所に描く
            message.setText(f"マス ({col}, {row})")
        else:                    # ← 壁のルールはここに書く
            draw_wall(win, col, row, kind)
            message.setText(f"壁 ({col}, {row}, {kind})")


main()
