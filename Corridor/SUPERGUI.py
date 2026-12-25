from graphics import *
from game import play
from player import human
from rules import SIZE
from rules import State


#定数、変数集
YOKO = 1200
TATE = 675
IRO = [
    color_rgb(0,155,130),    # 美しいエメラルドグリーンである、ボタンやマスの色に使用なう
    color_rgb(255,160,255),  # オシャレなピンク、ボタンが押されたときに使用なう
    color_rgb(80,80,80),     # 良い感じのグレー、背景の色なう
    color_rgb(180,0,230),    # 一番好きな感じの紫、文字の色なう
    color_rgb(220,0,255),     # ちょっとだけ明るい紫、二つ目の文字の色なう
    color_rgb(0,0,0)     # まっくろくろすけ
]

SUKIMA = 50 #マス同士の隙間の大きさを決定するよ
OOKISA = 40 #マスの大きさを決めるよ
SYOKITI = 40 #マスの初期値を決めるための数値、画面端からの距離を決めるよ
BOTANYOKO = 50 #ボタンの横のサイズを決める定数なんだわ
BOTANTATE = 100 #ボタンの縦のサイズを決める定数なんだわ
kazoeruyo = [0,0,0] #仮のカウント。ボタンとかが動いてるか確かめるよ
uturundesu = [False, False, False] #文字の移るか移ってないかを確認するためのブーリアン
mode = 0 #モードを管理するための変数
kabemode = 0 #壁のモードを管理するための変数、今回は縦を0、横を1とする

#GUIを作るよ
win = GraphWin("GUIpre", YOKO, TATE) 
win.setCoords(0.0, 0.0, YOKO, TATE) ##GUI内の座標の端っこを決定するよ、
#今回はGUIのサイズと同じになるようになってて右がYOKO、上がTATEだよ

def sikaku(x1, y1, x2, y2, iro):
    button = Rectangle(Point(x1, y1), Point(x2, y2))
    button.setFill(iro)
    button.draw(win)
    return button

def mozi(x, y, naiyou, size, iro):
    text = Text(Point(x, y), naiyou)
    text.setSize(size)
    text.setTextColor(iro)
    text.draw(win)
    return text

haikei = sikaku(0,0,YOKO,TATE,IRO[2])#背景を表示させるよ

def saisyo():
    global mode # modeの値を引き継ぐために使うよ
    # 最初に描写しとくものだよ
    erabe = mozi(600,510,"選びなう",30,IRO[3])
    nomabota = sikaku(350-BOTANTATE-80, 300-BOTANYOKO, 350+BOTANTATE+80, 300+BOTANYOKO, IRO[0])
    adobota = sikaku(850-BOTANTATE-80, 300-BOTANYOKO, 850+BOTANTATE+80, 300+BOTANYOKO, IRO[0])
    nomal = mozi(350, 310, "すごいノーマルモード", 18, IRO[3])
    adobanse = mozi(850, 310, "ウルトラアドバンスモード", 18, IRO[3])
    

    while True:
        #以下処理とか
        click = win.getMouse() #クリックされるのを待つよ。ついでにクリックされた場所を保存するよ
        if(350-BOTANTATE-80 < click.getX() < 350+BOTANTATE+80 and 300-BOTANYOKO < click.getY() < 300+BOTANYOKO):
            #nomabotaが押されたとき
            mode = 1
            nomabota2 = sikaku(350-BOTANTATE-80, 300-BOTANYOKO, 350+BOTANTATE+80, 300+BOTANYOKO, IRO[1])
            nomal2 = mozi(350, 310, "すごいノーマルモード", 18, IRO[3])
            time.sleep(0.2) #一か八かの0.2秒の停止だよ。ボタンの色が変わってるのがわかるように
            #色変化の解除
            nomal2.undraw()
            nomabota2.undraw()
            break

        if(850-BOTANTATE-80 < click.getX() < 850+BOTANTATE+80 and 300-BOTANYOKO < click.getY() < 300+BOTANYOKO):
            #adobotaが押されたとき
            mode = 2
            adobota2 = sikaku(850-BOTANTATE-80, 300-BOTANYOKO, 850+BOTANTATE+80, 300+BOTANYOKO, IRO[1])
            adobanse2 = mozi(850, 310, "ウルトラアドバンスモード", 18, IRO[3])
            time.sleep(0.2) #一か八かの0.2秒の停止だよ。ボタンの色が変わってるのがわかるように
            #色変化の解除
            adobota2.undraw()
            adobanse2.undraw()
            break

    #各項目の削除
    erabe.undraw()
    nomabota.undraw()
    adobota.undraw()
    nomal.undraw()
    adobanse.undraw()


def byousya():
    #場面転換用暗転
    anten = sikaku(0,0,YOKO,TATE,IRO[5])#背景を表示させるよ
    time.sleep(0.5) #一か八かの0.2秒の停止だよ。ボタンの色が変わってるのがわかるように
    anten.undraw()


    #初期描写
    # マスを表示するよ
    for r in range(SIZE):
        for c in range(SIZE):
            masu = sikaku(r*SUKIMA+SYOKITI, c*SUKIMA+SYOKITI, r*SUKIMA+SYOKITI+OOKISA, c*SUKIMA+SYOKITI+OOKISA, IRO[0])

    # 盤面だよと教えてあげる文字
    banmendayo = mozi(250, 550, "盤面DAYO!", 30, IRO[3])

    # 選択はここでやるよと教えてあげる文字
    sentakudayo = mozi(700, 400, "行動を選択しろYO!", 30, IRO[3])

    # 操作方法はここだよと教えてあげる文字
    sousadayo = mozi(1050, 500, "操作方法DAYO", 30, IRO[3])

    # モードを表示するための文字だよ
    if(mode == 1):
        modemozi = mozi(200, 620, "MODE:すごいノーマル", 20, IRO[3])
    else:
        modemozi = mozi(200, 620, "MODE:ウルトラアドバンス", 20, IRO[3])


    # 詳しいルールを説明するための場所
    sousa1 = mozi(1050, 400, "詳しい操作方法を入れる場所。", 15, IRO[4])
    sousa2 = mozi(1050, 360, "文章考えるの手伝って", 15, IRO[4])

    # 強制的にゲームを終了させるためのとこ
    owaributton = sikaku(1070-BOTANTATE, 165-BOTANYOKO, 1070+BOTANTATE, 165+BOTANYOKO, IRO[0])
    owari = mozi(1070, 165, "強制閉廷ボタン", 15, IRO[4])


    # 決定用ボタンを作るとこだよ
    keteibutton = sikaku(720-BOTANTATE, 215-BOTANYOKO, 720+BOTANTATE, 215+BOTANYOKO, IRO[0])
    ketei = mozi(720, 210, "決定用ボタンDAYO!", 15, IRO[4])

    erabou = mozi(700, 600, "壁の向きを選ぼう", 30, IRO[3])
    kabebako = sikaku(650,450,750,550,IRO[0])


def honhe():
    global kabemode
    # テキストを入力してもらう場所だよ
    inputText = Entry(Point(700, 300), 5)
    inputText.setText("")
    inputText.draw(win)


    # 壁の向きの図形
    tatekabe = sikaku(690, 455, 710, 545, IRO[3]) # 縦型の長方形（20×90）、最初は縦を表示
    naibu2 = mozi(1000, 650, "0:縦1:横",20, IRO[3])
    

    while True:
        click = win.getMouse() #クリックされるのを待つよ。ついでにクリックされた場所を保存するよ
        if(1070-BOTANTATE < click.getX() < 1070+BOTANTATE and 165-BOTANYOKO < click.getY() < 165+BOTANYOKO):
            win.close() #強制終了させるよ
            break

        #決定ボタンの座標と一致するような位置でクリックされたらという条件だよ
        if(720-BOTANTATE < click.getX() < 720+BOTANTATE and 210-BOTANYOKO < click.getY() < 210+BOTANYOKO):
            take = inputText.getText() # 入力された文字を受け取るよ
            kazoeruyo[0] = kazoeruyo[0] + 1 #押された回数を数えるよ

            #文章が書かれてたら一度削除するよ。重なっちゃうからね
            if(uturundesu[0] == True):
                kari.undraw()
                kari2.undraw()

            #ボタンの色を変えたいとこだよ
            keteibutton2 = sikaku(720-BOTANTATE, 215-BOTANYOKO, 720+BOTANTATE, 215+BOTANYOKO, IRO[1])

            #もう一度テキストを出してるのは図形だけ出すとレイヤー的に文字が隠れちゃうからです。
            ketei2 = mozi(720, 210, "決定用ボタンDAYO!", 15, IRO[4])

            #無事に押せた回数をカウントしてる文字と取得した文字を出してるよ
            kari = mozi(1000, 100, "無事におせたよ～ん:" + str(kazoeruyo[0]) + "回目", 15, IRO[4])
            kari2 = mozi(1000, 70, "入力された文字ぽよ:" + str(take), 15, IRO[4])

            uturundesu[0] = True #文字が表示されてるのを確認してるよ

            time.sleep(0.2) #一か八かの0.2秒の停止だよ。ボタンの色が変わってるのがわかるように
            keteibutton2.undraw() #色が変えたのを消してるよ。元の色に戻るね。
            ketei2.undraw()

        if(650 < click.getX() < 750 and 450 < click.getY() < 550):
            if(kabemode == 0):
                kabemode = 1 #内部数値を変更
                tatekabe.undraw()#縦向きの壁を消す
                kabebako2 = sikaku(650,450,750,550,IRO[1]) # 色変え
                yokokabe = sikaku(655, 490, 745, 510, IRO[3]) # 横型の長方形（90×20）
                time.sleep(0.2) #一か八かの0.2秒の停止だよ。ボタンの色が変わってるのがわかるように
                kabebako2.undraw() #色変更の削除

                #実際の場合は以下を消す(内部数値の確認のための内容)
                if(uturundesu[1] == True):
                    naibu.undraw()
                naibu = mozi(1000, 600, "現在の内部数値:" + str(kabemode), 15, IRO[4])
                uturundesu[1] = True
                

            else:
                kabemode = 0 #内部数値を変更
                yokokabe.undraw() #横向きの壁を消す
                kabebako2 = sikaku(650,450,750,550,IRO[1]) # 色変え
                tatekabe = sikaku(690, 455, 710, 545, IRO[3]) # 縦型の長方形（20×90)
                time.sleep(0.2) #一か八かの0.2秒の停止だよ。ボタンの色が変わってるのがわかるように
                kabebako2.undraw() #色変更の削除

                #実際の場合は以下を消す(内部数値の確認のための内容)
                if(uturundesu[1] == True):
                    naibu.undraw()
                naibu = mozi(1000, 600, "現在の内部数値:" + str(kabemode), 15, IRO[4])
                uturundesu[1] = True

            

saisyo()
byousya()
honhe()
