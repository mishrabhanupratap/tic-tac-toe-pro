
from game_logic import TicTacToe
from ai_v2 import find_best_move


# Create a game
game = TicTacToe()

# Prepare a board where AI (O) can win
game.board = [
    "O", "O", " ",
    "X", "X", " ",
    " ", " ", " "
]

# It is now AI's turn
game.current_player = "O"

# Ask AI for its best move
best_move = find_best_move(game.board)

print("AI selected position:", best_move)

# Apply AI move
result = game.make_move(best_move)

print("Move successful:", result)
print("Updated board:", game.board)

# Check winner
winner = game.check_winner()

print("Winner:", winner)

# Verify results
assert best_move == 2
assert result is True
assert winner == "O"

print("\nIntegration test passed!")

