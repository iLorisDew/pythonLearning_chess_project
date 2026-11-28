from pythonlearning_chess_project.board import Board
from pythonlearning_chess_project.movegen import generate_moves


def test_no_pieces_means_no_moves() -> None:
    assert list(generate_moves(Board())) == []
