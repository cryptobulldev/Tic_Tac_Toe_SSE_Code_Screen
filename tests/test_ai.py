from tic_tac_toe.infrastructure.ai.minimax_strategy import MinimaxStrategy
from tic_tac_toe.domain.board import Board
from tic_tac_toe.infrastructure.utils.enums import PlayerSymbol


def test_ai_blocks_opponent_win():
    b = Board()
    b.grid = [
        [PlayerSymbol.X, PlayerSymbol.X, PlayerSymbol.EMPTY],
        [PlayerSymbol.O, PlayerSymbol.EMPTY, PlayerSymbol.EMPTY],
        [PlayerSymbol.EMPTY, PlayerSymbol.EMPTY, PlayerSymbol.EMPTY],
    ]
    ai = MinimaxStrategy()
    move = ai.choose_move(b, PlayerSymbol.O)
    assert move == (0, 2)  # must block human win


def test_ai_takes_winning_move():
    b = Board()
    b.grid = [
        [PlayerSymbol.O, PlayerSymbol.O, PlayerSymbol.EMPTY],
        [PlayerSymbol.X, PlayerSymbol.X, PlayerSymbol.EMPTY],
        [PlayerSymbol.EMPTY, PlayerSymbol.EMPTY, PlayerSymbol.EMPTY],
    ]
    ai = MinimaxStrategy()
    move = ai.choose_move(b, PlayerSymbol.O)
    assert move == (0, 2)  # winning move
