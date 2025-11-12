from abc import ABC, abstractmethod
from typing import Tuple
from tic_tac_toe.infrastructure.utils.enums import PlayerSymbol
from tic_tac_toe.domain.board import Board


class Player(ABC):
    def __init__(self, symbol: PlayerSymbol):
        self.symbol = symbol

    @abstractmethod
    def get_move(self, board: Board) -> Tuple[int, int]:
        ...


class HumanPlayer(Player):
    def __init__(self, symbol: PlayerSymbol, input_provider=None):
        super().__init__(symbol)
        self.input_provider = input_provider or input

    def get_move(self, board: Board) -> Tuple[int, int]:
        while True:
            move = self.input_provider(f"Player {self.symbol.value}, enter row col: ")
            try:
                r, c = map(int, move.split())
                return r, c
            except ValueError:
                print("Invalid input, please enter two numbers (row col).")


class AIPlayer(Player):
    def __init__(self, symbol: PlayerSymbol, strategy):
        super().__init__(symbol)
        self.strategy = strategy

    def get_move(self, board: Board) -> Tuple[int, int]:
        return self.strategy.choose_move(board, self.symbol)
