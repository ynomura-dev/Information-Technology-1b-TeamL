from graphics import *
from game import play
from player import human
from rules import SIZE
from rules import State


# 画面設定・色・ゲーム状態の初期値
WINDOW_WIDTH = 1200
WINDOW_HEIGHT = 675
COLORS = [
    color_rgb(0,155,130),    # マス・ボタンの通常色
    color_rgb(255,160,255),  # ボタンの押下色
    color_rgb(80,80,80),     # 画面の背景色
    color_rgb(180,0,230),    # 見出し・通常文字の色
    color_rgb(220,0,255),     # 補助テキストの色
    color_rgb(0,0,0)     # 画面遷移時の暗転色
]

CELL_SPACING = 50 # 盤面のマスを配置する間隔
CELL_SIZE = 40 # 盤面のマスの一辺の長さ
BOARD_MARGIN = 40 # 盤面を画面端から離す余白
BUTTON_HALF_HEIGHT = 50 # ボタンの高さの半分（既存座標式に合わせた値）
BUTTON_HALF_WIDTH = 100 # ボタンの幅の半分（既存座標式に合わせた値）
click_counts = [0,0,0] # クリック回数を用途別に管理する
text_visible = [False, False, False] # テキストの表示状態を用途別に管理する
game_mode = 0 # ゲームモードを管理する（0: 未選択、1: 通常、2: 上級）
wall_orientation = 0 # 壁の向きを管理する（0: 縦、1: 横）

# GUIウィンドウを作成する
window = GraphWin("GUIpre", WINDOW_WIDTH, WINDOW_HEIGHT) 
window.setCoords(0.0, 0.0, WINDOW_WIDTH, WINDOW_HEIGHT) # 描画領域の座標範囲をウィンドウサイズに合わせる
# 原点を左下に置き、右端と上端を画面サイズに設定する

def draw_rectangle(x1, y1, x2, y2, color):
    rectangle = Rectangle(Point(x1, y1), Point(x2, y2))
    rectangle.setFill(color)
    rectangle.draw(window)
    return rectangle

def draw_text(x, y, content, font_size, color):
    text_object = Text(Point(x, y), content)
    text_object.setSize(font_size)
    text_object.setTextColor(color)
    text_object.draw(window)
    return text_object

background = draw_rectangle(0,0,WINDOW_WIDTH,WINDOW_HEIGHT,COLORS[2])# 背景用の矩形を描画する

def show_mode_selection():
    global game_mode # 関数外のゲームモードを更新する
    # モード選択画面のボタンとラベルを描画する
    selection_title = draw_text(600,510,"選びなう",30,COLORS[3])
    normal_button = draw_rectangle(350-BUTTON_HALF_WIDTH-80, 300-BUTTON_HALF_HEIGHT, 350+BUTTON_HALF_WIDTH+80, 300+BUTTON_HALF_HEIGHT, COLORS[0])
    advanced_button = draw_rectangle(850-BUTTON_HALF_WIDTH-80, 300-BUTTON_HALF_HEIGHT, 850+BUTTON_HALF_WIDTH+80, 300+BUTTON_HALF_HEIGHT, COLORS[0])
    normal_label = draw_text(350, 310, "すごいノーマルモード", 18, COLORS[3])
    advanced_label = draw_text(850, 310, "ウルトラアドバンスモード", 18, COLORS[3])
    

    while True:
        # モード選択のクリックを受け付ける
        mouse_click = window.getMouse() # クリックを待機し、その座標を取得する
        if(350-BUTTON_HALF_WIDTH-80 < mouse_click.getX() < 350+BUTTON_HALF_WIDTH+80 and 300-BUTTON_HALF_HEIGHT < mouse_click.getY() < 300+BUTTON_HALF_HEIGHT):
            # ノーマルモードを選択した場合
            game_mode = 1
            normal_pressed_button = draw_rectangle(350-BUTTON_HALF_WIDTH-80, 300-BUTTON_HALF_HEIGHT, 350+BUTTON_HALF_WIDTH+80, 300+BUTTON_HALF_HEIGHT, COLORS[1])
            normal_pressed_label = draw_text(350, 310, "すごいノーマルモード", 18, COLORS[3])
            time.sleep(0.2) # 押下演出が見えるように短時間停止する
            # 押下演出用の図形と文字を削除する
            normal_pressed_label.undraw()
            normal_pressed_button.undraw()
            break

        if(850-BUTTON_HALF_WIDTH-80 < mouse_click.getX() < 850+BUTTON_HALF_WIDTH+80 and 300-BUTTON_HALF_HEIGHT < mouse_click.getY() < 300+BUTTON_HALF_HEIGHT):
            # アドバンスモードを選択した場合
            game_mode = 2
            advanced_pressed_button = draw_rectangle(850-BUTTON_HALF_WIDTH-80, 300-BUTTON_HALF_HEIGHT, 850+BUTTON_HALF_WIDTH+80, 300+BUTTON_HALF_HEIGHT, COLORS[1])
            advanced_pressed_label = draw_text(850, 310, "ウルトラアドバンスモード", 18, COLORS[3])
            time.sleep(0.2) # 押下演出が見えるように短時間停止する
            # 押下演出用の図形と文字を削除する
            advanced_pressed_button.undraw()
            advanced_pressed_label.undraw()
            break

    # モード選択画面の図形と文字を削除する
    selection_title.undraw()
    normal_button.undraw()
    advanced_button.undraw()
    normal_label.undraw()
    advanced_label.undraw()


def draw_game_screen():
    # 画面遷移時に黒い矩形を一時的に表示する
    fade_overlay = draw_rectangle(0,0,WINDOW_WIDTH,WINDOW_HEIGHT,COLORS[5])# 背景用の矩形を描画する
    time.sleep(0.5) # 押下演出が見えるように短時間停止する
    fade_overlay.undraw()


    # ゲーム画面の初期表示
    # 盤面の各マスを描画する
    for r in range(SIZE):
        for c in range(SIZE):
            cell = draw_rectangle(r*CELL_SPACING+BOARD_MARGIN, c*CELL_SPACING+BOARD_MARGIN, r*CELL_SPACING+BOARD_MARGIN+CELL_SIZE, c*CELL_SPACING+BOARD_MARGIN+CELL_SIZE, COLORS[0])

    # 盤面の見出しを表示する
    board_title = draw_text(250, 550, "盤面DAYO!", 30, COLORS[3])

    # 操作エリアの見出しを表示する
    action_title = draw_text(700, 400, "行動を選択しろYO!", 30, COLORS[3])

    # 操作説明エリアの見出しを表示する
    instructions_title = draw_text(1050, 500, "操作方法DAYO", 30, COLORS[3])

    # 選択済みのゲームモードを表示する
    if(game_mode == 1):
        mode_label = draw_text(200, 620, "MODE:すごいノーマル", 20, COLORS[3])
    else:
        mode_label = draw_text(200, 620, "MODE:ウルトラアドバンス", 20, COLORS[3])


    # 操作説明の仮テキストを表示する
    instructions_line1 = draw_text(1050, 400, "詳しい操作方法を入れる場所。", 15, COLORS[4])
    instructions_line2 = draw_text(1050, 360, "文章考えるの手伝って", 15, COLORS[4])

    # 終了ボタンを描画する
    exit_button = draw_rectangle(1070-BUTTON_HALF_WIDTH, 165-BUTTON_HALF_HEIGHT, 1070+BUTTON_HALF_WIDTH, 165+BUTTON_HALF_HEIGHT, COLORS[0])
    exit_label = draw_text(1070, 165, "強制閉廷ボタン", 15, COLORS[4])


    # 決定ボタンを描画する
    confirm_button = draw_rectangle(720-BUTTON_HALF_WIDTH, 215-BUTTON_HALF_HEIGHT, 720+BUTTON_HALF_WIDTH, 215+BUTTON_HALF_HEIGHT, COLORS[0])
    confirm_label = draw_text(720, 210, "決定用ボタンDAYO!", 15, COLORS[4])

    wall_selection_title = draw_text(700, 600, "壁の向きを選ぼう", 30, COLORS[3])
    wall_selector = draw_rectangle(650,450,750,550,COLORS[0])


def run_game_loop():
    global wall_orientation
    # 文字入力欄を作成する
    input_field = Entry(Point(700, 300), 5)
    input_field.setText("")
    input_field.draw(window)


    # 壁の向きを示す図形を描画する
    vertical_wall = draw_rectangle(690, 455, 710, 545, COLORS[3]) # 初期状態は縦向きの壁を表示する
    orientation_legend = draw_text(1000, 650, "0:縦1:横",20, COLORS[3])
    

    while True:
        mouse_click = window.getMouse() # クリックを待機し、その座標を取得する
        if(1070-BUTTON_HALF_WIDTH < mouse_click.getX() < 1070+BUTTON_HALF_WIDTH and 165-BUTTON_HALF_HEIGHT < mouse_click.getY() < 165+BUTTON_HALF_HEIGHT):
            window.close() # 終了ボタンが押されたらウィンドウを閉じる
            break

        # 決定ボタンの範囲内をクリックした場合
        if(720-BUTTON_HALF_WIDTH < mouse_click.getX() < 720+BUTTON_HALF_WIDTH and 210-BUTTON_HALF_HEIGHT < mouse_click.getY() < 210+BUTTON_HALF_HEIGHT):
            entered_text = input_field.getText() # 入力欄の文字列を取得する
            click_counts[0] = click_counts[0] + 1 # 決定ボタンのクリック回数を加算する

            # 前回の表示があれば削除して重複を防ぐ
            if(text_visible[0] == True):
                click_count_label.undraw()
                input_value_label.undraw()

            # 押下演出用のボタンを重ねて描画する
            confirm_pressed_button = draw_rectangle(720-BUTTON_HALF_WIDTH, 215-BUTTON_HALF_HEIGHT, 720+BUTTON_HALF_WIDTH, 215+BUTTON_HALF_HEIGHT, COLORS[1])

            # 押下演出用の図形に隠れないようラベルを再描画する
            confirm_pressed_label = draw_text(720, 210, "決定用ボタンDAYO!", 15, COLORS[4])

            # クリック回数と入力内容を表示する
            click_count_label = draw_text(1000, 100, "無事におせたよ～ん:" + str(click_counts[0]) + "回目", 15, COLORS[4])
            input_value_label = draw_text(1000, 70, "入力された文字ぽよ:" + str(entered_text), 15, COLORS[4])

            text_visible[0] = True # 表示済みフラグを更新する

            time.sleep(0.2) # 押下演出が見えるように短時間停止する
            confirm_pressed_button.undraw() # 押下演出用の図形を削除して元の表示に戻す
            confirm_pressed_label.undraw()

        if(650 < mouse_click.getX() < 750 and 450 < mouse_click.getY() < 550):
            if(wall_orientation == 0):
                wall_orientation = 1 # 壁の向きの状態を切り替える
                vertical_wall.undraw()# 縦向きの壁を非表示にする
                wall_pressed_overlay = draw_rectangle(650,450,750,550,COLORS[1]) # 選択時の背景色を一時的に表示する
                horizontal_wall = draw_rectangle(655, 490, 745, 510, COLORS[3]) # 横向きの壁を描画する
                time.sleep(0.2) # 押下演出が見えるように短時間停止する
                wall_pressed_overlay.undraw() # 押下演出用の背景を削除する

                # デバッグ用の壁向き状態を表示する（完成時に削除予定）
                if(text_visible[1] == True):
                    orientation_status.undraw()
                orientation_status = draw_text(1000, 600, "現在の内部数値:" + str(wall_orientation), 15, COLORS[4])
                text_visible[1] = True
                

            else:
                wall_orientation = 0 # 壁の向きの状態を切り替える
                horizontal_wall.undraw() # 横向きの壁を非表示にする
                wall_pressed_overlay = draw_rectangle(650,450,750,550,COLORS[1]) # 選択時の背景色を一時的に表示する
                vertical_wall = draw_rectangle(690, 455, 710, 545, COLORS[3]) # 縦向きの壁を描画する
                time.sleep(0.2) # 押下演出が見えるように短時間停止する
                wall_pressed_overlay.undraw() # 押下演出用の背景を削除する

                # デバッグ用の壁向き状態を表示する（完成時に削除予定）
                if(text_visible[1] == True):
                    orientation_status.undraw()
                orientation_status = draw_text(1000, 600, "現在の内部数値:" + str(wall_orientation), 15, COLORS[4])
                text_visible[1] = True

            

show_mode_selection()
draw_game_screen()
run_game_loop()
