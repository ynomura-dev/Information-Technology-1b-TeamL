from graphics import *
from game import play
from player import human
from rules import SIZE
from rules import State


def gui():
    #定数名はアッパースケールで書く
    #グローバルにする必要のないものは、各関数内に閉じ、"実質的に"メイン関数と化している関数の中には書かない(というかそんな関数作るべきではないのだけれど)
    
    #初期変数とかの設定するとこ
    #最初にGUIのサイズを決めるよ
    yoko = 1200
    tate = 600
    win = GraphWin("GUIpre", yoko, tate) #GUIを作るよ
    #GUI内の座標の端っこを決定するよ
    win.setCoords(0.0, 0.0, yoko, tate) #今回はGUIのサイズと同じになるようになってて右がyoko、上がtateだよ
    sukima = 50 #マス同士の隙間の大きさを決定するよ
    masuiro = color_rgb(0,155,130) #マスの色を決めるよ。色は今回RGBで決めてるよ
    masuiro2 = color_rgb(255,160,255) #二つ目のマスの色を決めるよ。使い分けれて便利だね
    haikeiiro = color_rgb(80,80,80) #背景の色を決めるよ
    moziiro = color_rgb(180,0,230) #文字の色を決めるよ
    moziiro2 = color_rgb(220,0,255) #二つ目の文字の色を決めるよ。使い分けれて便利だね
    kazoeruyo = 0 #仮のカウント。ボタンとかが動いてるか確かめるよ
    uturundesu = False #仮のカウント用の文字の移るか移ってないかを確認するためのブーリアン


    #背景の色染めるとこ
    haikei = Rectangle(Point(0, 0), Point(yoko, tate)) #haikeiというものに長方形の大きさの情報を入れてるよ
    haikei.setFill(haikeiiro) #haikeiに色の情報を入れてるよ
    haikei.draw(win) #haikeiを表示させてるよ

    #マスの表示をさせるとこ
    #マスの数の分表示させるコード書くのめんどくさいからforでマスの回数分繰り返してるよ
    #大きさと隙間を固定して長方形の座標を変えることで位置をズラしてるよ
    for r in range(SIZE):
        for c in range(SIZE):
            masu = Rectangle(Point(r*sukima+40, c*sukima+40), Point((r*sukima+80), (c*sukima+80)))
            #sukimaでマスごとの間隔を決めてるよ。二つの+nの差が大きさになるよ。今回は40x40の正方形だよ
            masu.setFill(masuiro)
            masu.draw(win)


    #文字出すとこ
    #盤面だよと教えてあげる文字
    banmendayo = Text(Point(250, 550), "盤面DAYO!")
    banmendayo.setSize(30)
    banmendayo.setTextColor(moziiro)
    banmendayo.draw(win)


    #選択はここでやるよと教えてあげる文字
    sentakudayo = Text(Point(700, 400), "行動を選択しろYO!")
    sentakudayo.setSize(30)
    sentakudayo.setTextColor(moziiro)
    sentakudayo.draw(win)


    #操作方法はここだよと教えてあげる文字
    sousadayo = Text(Point(1050, 500), "操作方法DAYO")
    sousadayo.setSize(30)
    sousadayo.setTextColor(moziiro)
    sousadayo.draw(win)


    #詳しいルールを説明するための場所
    sousa1 = Text(Point(1050, 400), "詳しい操作方法を入れる場所。")
    sousa1.setSize(15)
    sousa1.setTextColor(moziiro2)
    sousa1.draw(win)
    
    sousa2 = Text(Point(1050, 360), "文章考えるの手伝って")
    sousa2.setSize(15)
    sousa2.setTextColor(moziiro2)
    sousa2.draw(win)

    #強制的にゲームを終了させるためのとこ
    owaributton = Rectangle(Point(970, 120), Point((1170), (210)))
    owaributton.setFill(masuiro)
    owaributton.draw(win)

    owari = Text(Point(1070, 165), "強制閉廷ボタン")
    owari.setSize(15)
    owari.setTextColor(moziiro2)
    owari.draw(win)


    #テキストを入力してもらう場所だよ。
    inputText = Entry(Point(700, 300), 5)
    inputText.setText("")
    inputText.draw(win)


    #決定用ボタンを作るとこだよ
    keteibutton = Rectangle(Point(620, 170), Point((820), (260)))
    keteibutton.setFill(masuiro)
    keteibutton.draw(win)
    
    ketei = Text(Point(720, 210), "決定用ボタンDAYO!")
    ketei.setSize(15)
    ketei.setTextColor(moziiro2)
    ketei.draw(win)

    
    while True: #条件が達成されるまで繰り返すよ
        s = State()

        # 残りの壁の枚数を取得して表示するよ
        nokori = Text(Point(400, 500), f"残りの壁  X:{s.walls_left[0]} O:{s.walls_left[1]}")
        nokori.setSize(15)
        nokori.setTextColor(moziiro2)
        nokori.draw(win)




        click = win.getMouse() #クリックされるのを待つよ。ついでにクリックされた場所を保存するよ
        #強制終了ボタンの座標と一致するような位置でクリックされたらという条件だよ
        if(970 < click.getX() < 1170 and 120 < click.getY() < 210):
            win.close() #強制終了させるよ
            break

        #決定ボタンの座標と一致するような位置でクリックされたらという条件だよ
        if(620 < click.getX() < 820 and 170 < click.getY() < 260):
            take = inputText.getText() # 入力された文字を受け取るよ
            kazoeruyo = kazoeruyo + 1 # #押された回数を数えるよ
            #文章が書かれてたら一度削除するよ。重なっちゃうからね
            if(uturundesu == True):
                kari.undraw()
                kari2.undraw()
                

            #ボタンの色を変えたいとこだよ
            keteibutton2 = Rectangle(Point(620, 170), Point((820), (260)))
            keteibutton2.setFill(masuiro2)
            keteibutton2.draw(win)
            #もう一度テキストを出してるのは図形だけ出すとレイヤー的に文字が隠れちゃうからです。
            ketei2 = Text(Point(720, 210), "決定用ボタンDAYO!")
            ketei2.setSize(15)
            ketei2.setTextColor(moziiro2)
            ketei2.draw(win)


            #無事に押せた回数をカウントしてる文字と取得した文字を出してるよ
            kari = Text(Point(1000, 100), "無事におせたよ～ん:" + str(kazoeruyo) + "回目")
            kari.setSize(15)
            kari.setTextColor(moziiro2)
            kari.draw(win)
            kari2 = Text(Point(1000, 70), "入力された文字ぽよ:" + str(take) )
            kari2.setSize(15)
            kari2.setTextColor(moziiro2)
            kari2.draw(win)
            uturundesu = True #文字が表示されてるのを確認してるよ

            time.sleep(0.2) #一か八かの0.2秒の停止だよ。ボタンの色が変わってるのがわかるように
            keteibutton2.undraw() #色が変えたのを消してるよ。元の色に戻るね。
            ketei2.undraw()
       
 


    


gui()
