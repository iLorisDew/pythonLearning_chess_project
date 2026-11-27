from pythonlearning_chess_project.board import Board
from pythonlearning_chess_project.square import Square


def render(board: Board) -> str:
    lines: list[str] = []
    for rank in range(7, -1, -1):
        cells: list[str] = []
        for file in range(8):
            cellSquare = board.piece_at(Square(file, rank))
            cells.append("." if cellSquare is None else cellSquare.symbol)
        lines.append(f"{rank + 1} " + " ".join(cells))
    lines.append("  a b c d e f g h")
    return "\n".join(lines)
