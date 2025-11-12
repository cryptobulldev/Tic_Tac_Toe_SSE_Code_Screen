import pytest
from tic_tac_toe.domain.board import Board
from tic_tac_toe.infrastructure.utils.enums import PlayerSymbol, MoveResult


def test_valid_move():
    b = Board()
    res = b.make_move(0, 0, PlayerSymbol.X)
    assert res == MoveResult.VALID
    assert b.grid[0][0] == PlayerSymbol.X


def test_invalid_out_of_bounds():
    b = Board()
    res = b.make_move(3, 3, PlayerSymbol.X)
    assert res == MoveResult.INVALID


def test_invalid_occupied_cell():
    b = Board()
    b.make_move(0, 0, PlayerSymbol.X)
    res = b.make_move(0, 0, PlayerSymbol.O)
    assert res == MoveResult.INVALID


def test_winner_row():
    b = Board()
    for c in range(3):
        b.make_move(0, c, PlayerSymbol.X)
    assert b._check_winner(PlayerSymbol.X)


def test_draw_condition():
    b = Board()
    moves = [
        (0, 0, PlayerSymbol.X), (0, 1, PlayerSymbol.O), (0, 2, PlayerSymbol.X),
        (1, 0, PlayerSymbol.X), (1, 1, PlayerSymbol.O), (1, 2, PlayerSymbol.O),
        (2, 0, PlayerSymbol.O), (2, 1, PlayerSymbol.X), (2, 2, PlayerSymbol.X)
    ]
    for r, c, p in moves:
        b.make_move(r, c, p)
    assert b.is_full()
    assert not b._check_winner(PlayerSymbol.X)
    assert not b._check_winner(PlayerSymbol.O)
