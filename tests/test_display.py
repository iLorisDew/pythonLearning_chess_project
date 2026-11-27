from pythonlearning_chess_project.board import Board
from pythonlearning_chess_project.display import render
from pythonlearning_chess_project.pieces import Color, Piece, PieceType
from pythonlearning_chess_project.square import Square


def test_render_two_kings() -> None:
    board = Board()
    board.set_piece(Square.from_name("e1"), Piece(Color.WHITE, PieceType.KING))
    board.set_piece(Square.from_name("e8"), Piece(Color.BLACK, PieceType.KING))
    expected = "\n".join(
        [
            "8 . . . . k . . .",
            "7 . . . . . . . .",
            "6 . . . . . . . .",
            "5 . . . . . . . .",
            "4 . . . . . . . .",
            "3 . . . . . . . .",
            "2 . . . . . . . .",
            "1 . . . . K . . .",
            "  a b c d e f g h",
        ]
    )
    assert render(board) == expected
