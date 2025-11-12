from tic_tac_toe.application.services.game_service import GameService
from tic_tac_toe.infrastructure.utils.enums import PlayerSymbol


def test_create_and_state():
    s = GameService()
    gid = s.create_game()
    state = s.get_state(gid)
    assert "board" in state
    assert state["status"] == "IN_PROGRESS"


def test_make_move_triggers_ai():
    s = GameService()
    gid = s.create_game()
    before = s.get_state(gid)
    res = s.make_move(gid, PlayerSymbol.X, 0, 0)
    after = s.get_state(gid)
    assert before != after
    assert "board" in res
