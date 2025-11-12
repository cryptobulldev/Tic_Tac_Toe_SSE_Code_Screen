from tic_tac_toe.domain.board import Board
from tic_tac_toe.domain.rules import RulesEngine
from tic_tac_toe.domain.player import Player
from tic_tac_toe.infrastructure.utils.enums import GameStatus, MoveResult


class Game:
    """Encapsulates a single game — board, players, and flow."""

    def __init__(self, player_x: Player, player_o: Player):
        self.board = Board()
        self.rules = RulesEngine(self.board)
        self.player_x = player_x
        self.player_o = player_o
        self.current_player = player_x
        self.status = GameStatus.IN_PROGRESS

    def play_turn(self):
        move = self.current_player.get_move(self.board)
        result = self.board.make_move(*move, self.current_player.symbol)
        if result == MoveResult.INVALID:
            raise ValueError("Invalid move")
        self.status = self.rules.evaluate(self.current_player.symbol)
        if not self.rules.is_game_over():
            self._swap_turns()

    def _swap_turns(self):
        self.current_player = (
            self.player_o if self.current_player == self.player_x else self.player_x
        )

    def get_state(self):
        return {
            "board": self.board.to_dict(),
            "status": self.status.name,
            "winner": (
                self.rules.get_winner().value if self.rules.get_winner() else None
            ),
            "current_player": self.current_player.symbol.value,
        }
