<<<<<<< HEAD
from game import play
from player import human

play([human, human])
=======
from functools import partial

import view_gui
from game import play
from player import human

players = [partial(human, ui=view_gui), partial(human, ui=view_gui)]
play(players, view_gui)
>>>>>>> 6756a528b97fc8c55ed50aad3adab058f8420a4821d551d577b15d24a312cb03
