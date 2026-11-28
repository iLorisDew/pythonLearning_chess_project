from dataclasses import dataclass
from typing import Self

from pythonlearning_chess_project.square import Square


@dataclass(frozen=True)
class Move:
    from_square: Square
    to_square: Square

    @classmethod
    def from_uci(cls, text: str) -> Self:
        if len(text) != 4:
            raise ValueError(f"Invalid UCI move: {text!r}")
        return cls(Square.from_name(text[:2]), Square.from_name(text[2:]))

    @property
    def uci(self) -> str:
        return self.from_square.name + self.to_square.name
