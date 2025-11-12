from math import inf
from typing import Tuple
from tic_tac_toe.infrastructure.ai.strategy_base import MoveStrategy
from tic_tac_toe.domain.board import Board
from tic_tac_toe.infrastructure.utils.enums import PlayerSymbol


class MinimaxStrategy(MoveStrategy):
    """Perfect AI using the Minimax algorithm."""

    def choose_move(self, board: Board, ai_symbol: PlayerSymbol) -> Tuple[int, int]:
        best_score, best_move = -inf, (-1, -1)
        for (r, c) in board.available_moves():
            sim = board.clone()
            sim.make_move(r, c, ai_symbol)
            score = self._minimax(sim, False, ai_symbol)
            if score > best_score:
                best_score, best_move = score, (r, c)
        return best_move

    def _minimax(self, board: Board, is_max: bool, ai: PlayerSymbol) -> float:
        opp = PlayerSymbol.O if ai == PlayerSymbol.X else PlayerSymbol.X
        if board._check_winner(ai):
            return 1
        elif board._check_winner(opp):
            return -1
        elif board.is_full():
            return 0
        scores = []
        for (r, c) in board.available_moves():
            sim = board.clone()
            sim.make_move(r, c, ai if is_max else opp)
            scores.append(self._minimax(sim, not is_max, ai))
        return (max if is_max else min)(scores)
