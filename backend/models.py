from pydantic import BaseModel
from typing import Optional, Literal
from enum import Enum


class PieceType(str, Enum):
    KING = "king"
    ADVISOR = "advisor"
    ELEPHANT = "elephant"
    HORSE = "horse"
    ROOK = "rook"
    CANNON = "cannon"
    PAWN = "pawn"


class PieceColor(str, Enum):
    RED = "red"
    BLACK = "black"


class Piece(BaseModel):
    type: PieceType
    color: PieceColor


class Position(BaseModel):
    row: int
    col: int


class Move(BaseModel):
    from_pos: Position
    to_pos: Position
    piece: Piece
    captured: Optional[Piece] = None
    notation: str

    class Config:
        populate_by_name = True


class MoveRequest(BaseModel):
    from_pos: Position
    to_pos: Position

    class Config:
        populate_by_name = True
        
    def __init__(self, **data):
        # Handle 'from' as 'from_pos'
        if 'from' in data:
            data['from_pos'] = data.pop('from')
        if 'to' in data:
            data['to_pos'] = data.pop('to')
        super().__init__(**data)


class GameStatus(str, Enum):
    PLAYING = "playing"
    RED_WINS = "red_wins"
    BLACK_WINS = "black_wins"
    DRAW = "draw"


class GameMode(str, Enum):
    PVP = "pvp"
    PVE = "pve"


class GameState(BaseModel):
    id: str
    board: list[list[Optional[Piece]]]
    currentTurn: PieceColor
    status: GameStatus
    isCheck: bool
    checkedKing: Optional[Position] = None
    moveHistory: list[Move]
    mode: GameMode


class NewGameRequest(BaseModel):
    mode: GameMode = GameMode.PVP
