from tic_tac_toe.domain.rules import RulesEngine
from tic_tac_toe.domain.board import Board
from tic_tac_toe.infrastructure.utils.enums import PlayerSymbol, GameStatus


def test_rules_detects_win():
    b = Board()
    for c in range(3):
        b.make_move(0, c, PlayerSymbol.X)
    rules = RulesEngine(b)
    assert rules.evaluate(PlayerSymbol.X) == GameStatus.FINISHED
    assert rules.get_winner() == PlayerSymbol.X


def test_rules_detects_draw():
    b = Board()
    b.grid = [
        [PlayerSymbol.X, PlayerSymbol.O, PlayerSymbol.X],
        [PlayerSymbol.O, PlayerSymbol.O, PlayerSymbol.X],
        [PlayerSymbol.X, PlayerSymbol.X, PlayerSymbol.O],
    ]
    rules = RulesEngine(b)
    assert rules.evaluate(PlayerSymbol.X) == GameStatus.FINISHED
    assert rules.get_winner() is None
