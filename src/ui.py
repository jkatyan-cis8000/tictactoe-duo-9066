class UI:
    def display_board(self, board):
        rows = []
        for i, row in enumerate(board):
            row_str = []
            for j, cell in enumerate(row):
                if cell is None:
                    row_str.append(' ')
                else:
                    row_str.append(cell)
            rows.append(' | '.join(row_str))
        print('\n---------\n'.join(rows))

    def get_player_input(self, player) -> tuple[int, int]:
        while True:
            try:
                move = input(f"Player {player}, enter your move (row col): ")
                parts = move.strip().split()
                if len(parts) != 2:
                    print("Please enter two numbers separated by space.")
                    continue
                row = int(parts[0]) - 1
                col = int(parts[1]) - 1
                if row < 0 or row > 2 or col < 0 or col > 2:
                    print("Row and column must be between 1 and 3.")
                    continue
                return row, col
            except ValueError:
                print("Please enter valid numbers.")

    def display_winner(self, winner):
        if winner is None:
            print("It's a draw!")
        else:
            print(f"Player {winner} wins!")

    def play_again(self) -> bool:
        while True:
            response = input("Play again? (y/n): ").strip().lower()
            if response in ('y', 'yes'):
                return True
            if response in ('n', 'no'):
                return False
            print("Please enter 'y' or 'n'.")
