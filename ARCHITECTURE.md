# ARCHITECTURE.md

Written by team-lead before spawning teammates. This is the shared blueprint —
teammates read it to understand what they are building and how their module fits.
Update it when the structure changes; do not let it drift from the actual code.

## Module Structure

- src/board.py: 3x3 grid state, move validation, win/draw detection
- src/game.py: turn management, player state, game loop coordination
- src/ui.py: terminal rendering, user input parsing, game flow control
- tests/test_board.py: unit tests for Board class
- tests/test_game.py: unit tests for Game class
- main.py: entry point that wires everything together

## Interfaces

### board.py
- `class Board`: manages the 3x3 grid state
  - `__init__()`: initializes empty 3x3 grid
  - `is_valid(row, col) -> bool`: checks if move is valid (within bounds and cell empty)
  - `apply_move(row, col, player) -> bool`: places player's mark, returns success
  - `check_winner() -> str | None`: returns 'X', 'O', or None if no winner
  - `is_full() -> bool`: returns True if board is full
  - `get_cell(row, col) -> str | None`: returns mark at position or None

### game.py
- `class Game`: orchestrates game flow
  - `__init__()`: initializes board, sets current player to 'X'
  - `make_move(row, col) -> dict`: attempts move, returns result with status and winner if any
  - `get_current_player() -> str`: returns current player ('X' or 'O')
  - `is_game_over() -> bool`: returns True if won or drawn
  - `get_board_state() -> list[list]`: returns copy of board grid

### ui.py
- `class UI`: handles user interaction
  - `display_board(board)`: prints current board state
  - `get_player_input(player) -> tuple[int, int]`: prompts for row, col (1-indexed)
  - `display_winner(winner)`: announces winner or draw
  - `play_again() -> bool`: asks if players want another game

### main.py
- Entry point that creates Game and UI instances, runs game loop

## Shared Data Structures

### Cell State
- `None`: empty cell
- `'X'`: player X's mark
- `'O'`: player O's mark

### Move Result
```python
{
    'success': bool,          # True if move was valid and applied
    'winner': str | None,     # 'X', 'O', or None
    'draw': bool,             # True if board is full with no winner
    'current_player': str     # Next player to move
}
```

### Game Status
```python
{
    'game_over': bool,
    'winner': str | None,
    'draw': bool,
    'board': list[list[str | None]]
}
```

## External Dependencies

- No external dependencies required (uses only Python standard library)
