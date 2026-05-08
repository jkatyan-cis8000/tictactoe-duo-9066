import sys
sys.path.insert(0, '/workspace/tictactoe-duo-9066')

from src.board import Board


def test_board_init():
    board = Board()
    assert len(board._grid) == 3
    assert len(board._grid[0]) == 3
    for row in board._grid:
        for cell in row:
            assert cell is None
    print("test_board_init passed")


def test_board_is_valid():
    board = Board()
    assert board.is_valid(0, 0) == True
    assert board.is_valid(2, 2) == True
    assert board.is_valid(-1, 0) == False
    assert board.is_valid(3, 0) == False
    assert board.is_valid(0, -1) == False
    assert board.is_valid(0, 3) == False
    print("test_board_is_valid passed")


def test_board_apply_move():
    board = Board()
    assert board.apply_move(0, 0, 'X') == True
    assert board.get_cell(0, 0) == 'X'
    assert board.apply_move(0, 0, 'O') == False
    print("test_board_apply_move passed")


def test_board_check_winner_row():
    board = Board()
    board.apply_move(0, 0, 'X')
    board.apply_move(0, 1, 'X')
    board.apply_move(0, 2, 'X')
    assert board.check_winner() == 'X'
    print("test_board_check_winner_row passed")


def test_board_check_winner_col():
    board = Board()
    board.apply_move(0, 0, 'O')
    board.apply_move(1, 0, 'O')
    board.apply_move(2, 0, 'O')
    assert board.check_winner() == 'O'
    print("test_board_check_winner_col passed")


def test_board_check_winner_diag():
    board = Board()
    board.apply_move(0, 0, 'X')
    board.apply_move(1, 1, 'X')
    board.apply_move(2, 2, 'X')
    assert board.check_winner() == 'X'
    print("test_board_check_winner_diag passed")


def test_board_is_full():
    board = Board()
    assert board.is_full() == False
    board.apply_move(0, 0, 'X')
    board.apply_move(0, 1, 'O')
    board.apply_move(0, 2, 'X')
    board.apply_move(1, 0, 'O')
    board.apply_move(1, 1, 'X')
    board.apply_move(1, 2, 'O')
    board.apply_move(2, 0, 'X')
    board.apply_move(2, 1, 'O')
    board.apply_move(2, 2, 'X')
    assert board.is_full() == True
    print("test_board_is_full passed")


if __name__ == '__main__':
    test_board_init()
    test_board_is_valid()
    test_board_apply_move()
    test_board_check_winner_row()
    test_board_check_winner_col()
    test_board_check_winner_diag()
    test_board_is_full()
    print("All board tests passed!")
