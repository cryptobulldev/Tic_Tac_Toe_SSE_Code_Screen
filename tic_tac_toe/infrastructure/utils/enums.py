from enum import Enum, auto

class PlayerSymbol(str, Enum):
    X = "X"
    O = "O"
    EMPTY = " "

class MoveResult(Enum):
    VALID = auto()
    INVALID = auto()
    WIN = auto()
    DRAW = auto()

class GameStatus(Enum):
    IN_PROGRESS = auto()
    FINISHED = auto()
