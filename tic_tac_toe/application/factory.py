from tic_tac_toe.domain.game import Game
from tic_tac_toe.domain.player import HumanPlayer, AIPlayer
from tic_tac_toe.infrastructure.ai.minimax_strategy import MinimaxStrategy
from tic_tac_toe.infrastructure.utils.enums import PlayerSymbol


class GameFactory:
    """Factory pattern — creates different game configurations."""

    @staticmethod
    def create_singleplayer() -> Game:
        return Game(
            player_x=HumanPlayer(PlayerSymbol.X),
            player_o=AIPlayer(PlayerSymbol.O, MinimaxStrategy())
        )

    @staticmethod
    def create_multiplayer() -> Game:
        return Game(
            player_x=HumanPlayer(PlayerSymbol.X),
            player_o=HumanPlayer(PlayerSymbol.O)
        )
