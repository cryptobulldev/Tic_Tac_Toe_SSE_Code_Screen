from abc import ABC, abstractmethod
from tic_tac_toe.domain.board import Board
from tic_tac_toe.infrastructure.utils.enums import PlayerSymbol


class MoveStrategy(ABC):
    @abstractmethod
    def choose_move(self, board: Board, symbol: PlayerSymbol):
        """Return (row, col) for next move."""
        ...
