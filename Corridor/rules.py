SIZE = 9                    //盤面のサイズ,正方形の一辺長
START = [(SIZE - 1, SIZE // 2), (0, SIZE // 2)]    //初期位置

class State:
    def __init__(self):
        self.pawns = list(START)