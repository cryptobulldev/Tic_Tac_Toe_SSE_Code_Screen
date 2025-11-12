from typing import Optional
from tic_tac_toe.infrastructure.utils.enums import PlayerSymbol, GameStatus
from tic_tac_toe.domain.board import Board

class RulesEngine:
    """Encapsulates all win/draw rule logic."""

    def __init__(self, board: Board):
        self.board = board
        self.status = GameStatus.IN_PROGRESS
        self._winner: Optional[PlayerSymbol] = None

    def evaluate(self, last_player: PlayerSymbol) -> GameStatus:
        if self.board._check_winner(last_player):
            self.status = GameStatus.FINISHED
            self._winner = last_player
        elif self.board.is_full():
            self.status = GameStatus.FINISHED
            self._winner = None
        else:
            self.status = GameStatus.IN_PROGRESS
        return self.status

    def is_game_over(self):
        return self.status == GameStatus.FINISHED

    def get_winner(self):
        return self._winner
