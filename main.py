from src.game import Game
from src.ui import UI


def main():
    while True:
        game = Game()
        ui = UI()
        
        while not game.is_game_over():
            ui.display_board(game.get_board_state())
            row, col = ui.get_player_input(game.get_current_player())
            result = game.make_move(row, col)
            if not result['success']:
                print("Invalid move. Cell is already taken or out of bounds.")
        
        ui.display_board(game.get_board_state())
        winner = game.get_winner()
        ui.display_winner(winner)
        
        if not ui.play_again():
            break


if __name__ == '__main__':
    main()
