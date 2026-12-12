
from game_logic import TicTacToe

game = TicTacToe()

# X makes the first move
assert game.make_move(0) is True
assert game.current_player == "O"

# O makes the second move
assert game.make_move(1) is True
assert game.current_player == "X"

# X cannot play in an occupied position
assert game.make_move(1) is False

# O cannot play when it is X's turn
assert game.make_move(2, "O") is False

# X makes another move
assert game.make_move(4) is True

# Reset the game
game.reset()

assert game.current_player == "X"
assert game.board == [" "] * 9

print("All turn-management tests passed!")

