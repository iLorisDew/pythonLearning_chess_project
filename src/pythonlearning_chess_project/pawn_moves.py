from collections.abc import Iterator

from pythonlearning_chess_project.board import Board
from pythonlearning_chess_project.move import Move
from pythonlearning_chess_project.pieces import Piece
from pythonlearning_chess_project.square import Square


def pawn_moves(board: Board, square: Square, piece: Piece) -> Iterator[Move]:
    # Pawns: written in the light task.
    return iter([])
