from typing import Protocol

from rules import State

Wall = tuple[int, int, str]
Position = tuple[float, float]


class UI(Protocol):
    def draw_board(self, state: State) -> None: ...

    def show_text(self, row: int, text: str) -> None: ...

    def get_input(self) -> tuple[str, Position | None]: ...

    def position_to_wall(self, position: Position) -> Wall | None: ...

    def forget_clicks(self) -> None: ...

    def wait_key(self) -> None: ...
