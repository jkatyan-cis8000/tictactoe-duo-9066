from .board import Board


class Game:
    def __init__(self):
        self._board = Board()
        self._current_player = 'X'

    def make_move(self, row, col) -> dict:
        result = {
            'success': False,
            'winner': None,
            'draw': False,
            'current_player': self._current_player
        }
        if self._board.apply_move(row, col, self._current_player):
            result['success'] = True
            winner = self._board.check_winner()
            if winner:
                result['winner'] = winner
                result['current_player'] = None
            elif self._board.is_full():
                result['draw'] = True
                result['current_player'] = None
            else:
                self._current_player = 'O' if self._current_player == 'X' else 'X'
                result['current_player'] = self._current_player
        return result

    def get_current_player(self) -> str:
        return self._current_player

    def is_game_over(self) -> bool:
        return self._board.check_winner() is not None or self._board.is_full()

    def get_board_state(self) -> list[list]:
        return [row.copy() for row in self._board._grid]

    def get_winner(self) -> str | None:
        return self._board.check_winner()
