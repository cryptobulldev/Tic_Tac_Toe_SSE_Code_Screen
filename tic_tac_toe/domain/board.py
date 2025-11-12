from dataclasses import dataclass, field
from typing import List
from tic_tac_toe.infrastructure.utils.enums import PlayerSymbol, MoveResult


@dataclass
class Board:
    """Handles board state, move validation, and win logic (pure domain logic)."""
    size: int = 3
    grid: List[List[PlayerSymbol]] = field(
        default_factory=lambda: [
            [PlayerSymbol.EMPTY for _ in range(3)] for _ in range(3)
        ]
    )

    def make_move(self, row: int, col: int, player: PlayerSymbol) -> MoveResult:
        if not self._is_valid_move(row, col):
            return MoveResult.INVALID
        self.grid[row][col] = player
        if self._check_winner(player):
            return MoveResult.WIN
        if self.is_full():
            return MoveResult.DRAW
        return MoveResult.VALID

    def _is_valid_move(self, row: int, col: int) -> bool:
        return (
            0 <= row < self.size
            and 0 <= col < self.size
            and self.grid[row][col] == PlayerSymbol.EMPTY
        )

    def _check_winner(self, player: PlayerSymbol) -> bool:
        lines = (
            [row for row in self.grid] +
            [[self.grid[r][c] for r in range(self.size)] for c in range(self.size)] +
            [[self.grid[i][i] for i in range(self.size)]] +
            [[self.grid[i][self.size - 1 - i] for i in range(self.size)]]
        )
        return any(all(cell == player for cell in line) for line in lines)

    def is_full(self) -> bool:
        return all(cell != PlayerSymbol.EMPTY for row in self.grid for cell in row)

    def available_moves(self):
        return [
            (r, c)
            for r in range(self.size)
            for c in range(self.size)
            if self.grid[r][c] == PlayerSymbol.EMPTY
        ]

    def clone(self):
        b = Board()
        b.grid = [row.copy() for row in self.grid]
        return b

    def to_dict(self):
        return {"grid": [[cell.value for cell in row] for row in self.grid]}

    def __str__(self):
        return "\n---------\n".join(
            " | ".join(cell.value for cell in row) for row in self.grid
        )
