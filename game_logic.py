
# All possible winning combinations
WINNING_COMBINATIONS = (
    (0, 1, 2),
    (3, 4, 5),
    (6, 7, 8),
    (0, 3, 6),
    (1, 4, 7),
    (2, 5, 8),
    (0, 4, 8),
    (2, 4, 6)
)


def get_winning_line(board):
    for a, b, c in WINNING_COMBINATIONS:
        if board[a] == board[b] == board[c] != " ":
            return a, b, c

    return None


def check_winner(board):
    line = get_winning_line(board)

    if line is not None:
        return board[line[0]]

    return None


class TicTacToe:

    def __init__(self):
        self.board = [" "] * 9
        self.current_player = "X"

    def make_move(self, position, symbol=None):

        if symbol is None:
            symbol = self.current_player

        # Validate the move
        if type(position) is not int or not 0 <= position <= 8:
            return False

        if symbol not in ("X", "O"):
            return False

        if symbol != self.current_player:
            return False

        if self.board[position] != " ":
            return False

        if self.is_game_over():
            return False

        self.board[position] = symbol

        # Switch turns if the game is still running
        if not self.is_game_over():
            self.current_player = "O" if symbol == "X" else "X"

        return True

    def check_winner(self):
        return check_winner(self.board)

    def get_winning_line(self):
        return get_winning_line(self.board)

    def is_draw(self):
        return self.check_winner() is None and " " not in self.board

    def is_game_over(self):
        return self.check_winner() is not None or " " not in self.board

    def reset(self):
        self.board = [" "] * 9
        self.current_player = "X"


if __name__ == "__main__":
    game = TicTacToe()

    print("Initial board:", game.board)

    for move in [0, 3, 1, 4, 2]:
        game.make_move(move)

    print("Final board:", game.board)
    print("Winner:", game.check_winner())
    print("Winning line:", game.get_winning_line())
    print("Game over:", game.is_game_over())
    print("Move after game over:", game.make_move(8))
