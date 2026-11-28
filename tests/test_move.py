import pytest

from pythonlearning_chess_project.move import Move
from pythonlearning_chess_project.square import Square


def test_move_from_uci() -> None:
    move = Move.from_uci("e2e4")
    assert move.from_square == Square.from_name("e2")
    assert move.to_square == Square.from_name("e4")


def test_move_uci() -> None:
    assert Move(Square.from_name("g1"), Square.from_name("f3")).uci == "g1f3"


@pytest.mark.parametrize("text", ["", "e2", "e2e", "e2e44", "z2e4"])
def test_invalid_uci_is_rejected(text: str) -> None:
    with pytest.raises(ValueError):
        Move.from_uci(text)
