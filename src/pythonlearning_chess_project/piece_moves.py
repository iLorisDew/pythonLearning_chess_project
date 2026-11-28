from collections.abc import Iterator

from pythonlearning_chess_project.board import Board
from pythonlearning_chess_project.move import Move
from pythonlearning_chess_project.pieces import Piece
from pythonlearning_chess_project.square import Square


def piece_moves(board: Board, square: Square, piece: Piece) -> Iterator[Move]:
    # Knight, bishop, rook, queen and king: written in the main task.
    return iter([])
