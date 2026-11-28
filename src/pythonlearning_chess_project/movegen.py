from collections.abc import Iterator

from pythonlearning_chess_project.board import Board
from pythonlearning_chess_project.move import Move
from pythonlearning_chess_project.pawn_moves import pawn_moves
from pythonlearning_chess_project.piece_moves import piece_moves
from pythonlearning_chess_project.pieces import PieceType


def generate_moves(board: Board) -> Iterator[Move]:
    for square, piece in board.pieces(board.turn):
        if piece.kind is PieceType.PAWN:
            yield from pawn_moves(board, square, piece)
        else:
            yield from piece_moves(board, square, piece)
