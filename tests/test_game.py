from tic_tac_toe.domain.game import Game
from tic_tac_toe.domain.player import HumanPlayer
from tic_tac_toe.infrastructure.utils.enums import PlayerSymbol


def test_game_play_and_turn_swap(monkeypatch):
    moves = iter(["0 0", "1 1", "0 1", "1 0", "0 2"])
    human = HumanPlayer(PlayerSymbol.X, input_provider=lambda _: next(moves))
    other = HumanPlayer(PlayerSymbol.O, input_provider=lambda _: next(moves))
    g = Game(human, other)

    while not g.rules.is_game_over():
        g.play_turn()
    assert g.rules.get_winner() == PlayerSymbol.X
