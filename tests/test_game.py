
from game_logic import TicTacToe

game = TicTacToe()

# Test 1: Initial game state
assert game.board == [" "] * 9
assert game.current_player == "X"
print("Test 1 passed: Initial game state.")

# Test 2: Valid move
assert game.make_move(0, "X") is True
print("Test 2 passed: Valid move.")

# Test 3: Occupied position
assert game.make_move(0, "O") is False
print("Test 3 passed: Occupied position rejected.")

# Test 4: Invalid positions
assert game.make_move(9, "O") is False
assert game.make_move(-1, "O") is False
print("Test 4 passed: Invalid positions rejected.")

# Test 5: Incorrect player turn
assert game.make_move(1, "X") is False
print("Test 5 passed: Incorrect turn rejected.")

# Test 6: Winning condition
assert game.make_move(3, "O") is True
assert game.make_move(1, "X") is True
assert game.make_move(4, "O") is True
assert game.make_move(2, "X") is True

assert game.check_winner() == "X"
assert game.get_winning_line() == (0, 1, 2)
assert game.is_game_over() is True
print("Test 6 passed: Winner detected correctly.")

# Test 7: Move after game over
assert game.make_move(5, "O") is False
print("Test 7 passed: Move after game over rejected.")

# Test 8: Reset game
game.reset()

assert game.board == [" "] * 9
assert game.check_winner() is None
assert game.current_player == "X"
assert game.is_game_over() is False
print("Test 8 passed: Game reset successfully.")

# Test 9: Draw detection
for position in [0, 1, 2, 4, 3, 5, 7, 6, 8]:
    assert game.make_move(position) is True

assert game.is_draw() is True
assert game.check_winner() is None
assert game.is_game_over() is True
print("Test 9 passed: Draw detected correctly.")

print("\nAll 9 game logic tests passed successfully!")
