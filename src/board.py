class Board:
    """Manages the 3x3 grid state for Tic-Tac-Toe."""

    def __init__(self):
        """Initialize an empty 3x3 grid."""
        self._grid = [[None] * 3 for _ in range(3)]

    def is_valid(self, row, col):
        """Check if move is valid (within bounds and cell empty)."""
        if row < 0 or row > 2 or col < 0 or col > 2:
            return False
        return self._grid[row][col] is None

    def apply_move(self, row, col, player):
        """Place player's mark, returns success."""
        if not self.is_valid(row, col):
            return False
        self._grid[row][col] = player
        return True

    def check_winner(self):
        """Return 'X', 'O', or None if no winner."""
        lines = []

        rows = self._grid
        cols = [[self._grid[r][c] for r in range(3)] for c in range(3)]
        diag1 = [self._grid[i][i] for i in range(3)]
        diag2 = [self._grid[i][2 - i] for i in range(3)]

        lines = rows + cols + [diag1, diag2]

        for line in lines:
            if line[0] is not None and line[0] == line[1] == line[2]:
                return line[0]

        return None

    def is_full(self):
        """Return True if board is full."""
        return all(cell is not None for row in self._grid for cell in row)

    def get_cell(self, row, col):
        """Return mark at position or None."""
        if row < 0 or row > 2 or col < 0 or col > 2:
            return None
        return self._grid[row][col]
