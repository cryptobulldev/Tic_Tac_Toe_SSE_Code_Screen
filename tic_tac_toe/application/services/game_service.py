from uuid import uuid4
from typing import Dict, Optional
from tic_tac_toe.application.factory import GameFactory
from tic_tac_toe.domain.game import Game
from tic_tac_toe.infrastructure.utils.enums import PlayerSymbol


class GameService:
    """Facade — manages multiple games and API-ready interactions."""

    def __init__(self):
        self._games: Dict[str, Game] = {}

    def create_game(self, mode: str = "singleplayer") -> str:
        game = (
            GameFactory.create_multiplayer()
            if mode == "multiplayer"
            else GameFactory.create_singleplayer()
        )
        gid = str(uuid4())
        self._games[gid] = game
        return gid

    def get_game(self, gid: str) -> Optional[Game]:
        return self._games.get(gid)

    def get_state(self, gid: str) -> dict:
        game = self.get_game(gid)
        return {"error": "Game not found."} if not game else game.get_state()

    def make_move(self, gid: str, player: PlayerSymbol, row: int, col: int) -> dict:
        game = self.get_game(gid)
        if not game:
            return {"error": "Game not found."}
        if game.current_player.symbol != player:
            return {"error": f"It is {game.current_player.symbol.value}'s turn."}

        result = game.board.make_move(row, col, player)
        game.status = game.rules.evaluate(player)
        if game.rules.is_game_over():
            return game.get_state()

        game._swap_turns()
        next_player = game.current_player

        if hasattr(next_player, "strategy"):
            ai_move = next_player.get_move(game.board)
            game.board.make_move(*ai_move, next_player.symbol)
            game.status = game.rules.evaluate(next_player.symbol)
            if not game.rules.is_game_over():
                game._swap_turns()

        return game.get_state()

    def delete_game(self, gid: str) -> bool:
        return bool(self._games.pop(gid, None))
