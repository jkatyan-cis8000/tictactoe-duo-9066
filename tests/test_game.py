import sys
sys.path.insert(0, '/workspace/tictactoe-duo-9066')

from src.game import Game


def test_game_init():
    game = Game()
    assert game.get_current_player() == 'X'
    assert len(game.get_board_state()) == 3
    print("test_game_init passed")


def test_game_turn_alternation():
    game = Game()
    game.make_move(0, 0)
    assert game.get_current_player() == 'O'
    game.make_move(1, 0)
    assert game.get_current_player() == 'X'
    print("test_game_turn_alternation passed")


def test_game_move_validation():
    game = Game()
    result1 = game.make_move(0, 0)
    assert result1['success'] == True
    result2 = game.make_move(0, 0)
    assert result2['success'] == False
    print("test_game_move_validation passed")


def test_game_x_wins_row():
    game = Game()
    game.make_move(0, 0)
    game.make_move(1, 0)
    game.make_move(0, 1)
    game.make_move(1, 1)
    game.make_move(0, 2)
    assert game.is_game_over() == True
    assert game.get_winner() == 'X'
    print("test_game_x_wins_row passed")


def test_game_o_wins_col():
    game = Game()
    game.make_move(0, 0)
    game.make_move(0, 1)
    game.make_move(1, 0)
    game.make_move(1, 1)
    game.make_move(2, 2)
    game.make_move(2, 1)
    assert game.is_game_over() == True
    assert game.get_winner() == 'O'
    print("test_game_o_wins_col passed")


def test_game_x_wins_diag():
    game = Game()
    game.make_move(0, 0)
    game.make_move(1, 0)
    game.make_move(1, 1)
    game.make_move(2, 0)
    game.make_move(2, 2)
    assert game.is_game_over() == True
    assert game.get_winner() == 'X'
    print("test_game_x_wins_diag passed")


def test_game_draw():
    game = Game()
    game.make_move(0, 0)
    game.make_move(1, 0)
    game.make_move(0, 1)
    game.make_move(1, 1)
    game.make_move(2, 0)
    game.make_move(0, 2)
    game.make_move(2, 1)
    game.make_move(2, 2)
    game.make_move(1, 2)
    assert game.is_game_over() == True
    assert game.get_winner() == None
    print("test_game_draw passed")


def test_game_game_over_detection():
    game = Game()
    assert game.is_game_over() == False
    game.make_move(0, 0)
    assert game.is_game_over() == False
    game.make_move(1, 0)
    game.make_move(0, 1)
    game.make_move(1, 1)
    game.make_move(0, 2)
    assert game.is_game_over() == True
    print("test_game_game_over_detection passed")


if __name__ == '__main__':
    test_game_init()
    test_game_turn_alternation()
    test_game_move_validation()
    test_game_x_wins_row()
    test_game_o_wins_col()
    test_game_x_wins_diag()
    test_game_draw()
    test_game_game_over_detection()
    print("All game tests passed!")
