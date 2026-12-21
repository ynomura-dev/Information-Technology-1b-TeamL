from functools import partial

import view_gui
from game import play
from player import human

players = [partial(human, ui=view_gui), partial(human, ui=view_gui)]
play(players, view_gui)
