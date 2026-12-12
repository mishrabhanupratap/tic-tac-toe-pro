
from ai_v2 import get_ai_move, find_best_move


# Test 1: AI should take an immediate winning move
board = [
    "O", "O", " ",
    "X", "X", " ",
    " ", " ", " "
]

move = get_ai_move(board, "hard")

assert move == 2

print("Test 1 passed: AI finds winning move.")


# Test 2: AI should block the opponent
board = [
    "X", "X", " ",
    "O", " ", " ",
    " ", "O", " "
]

move = get_ai_move(board, "hard")

assert move == 2

print("Test 2 passed: AI blocks opponent.")


# Test 3: Easy difficulty
board = [" "] * 9

move = get_ai_move(board, "easy")

assert move in range(9)

print("Test 3 passed: Easy difficulty.")


# Test 4: Medium difficulty
board = [" "] * 9

move = get_ai_move(board, "medium")

assert move in range(9)

print("Test 4 passed: Medium difficulty.")


# Test 5: Hard difficulty
board = [" "] * 9

move = get_ai_move(board, "hard")

assert move in range(9)

print("Test 5 passed: Hard difficulty.")


# Test 6: No moves available
board = [
    "X", "O", "X",
    "X", "O", "O",
    "O", "X", "X"
]

move = get_ai_move(board, "hard")

assert move is None

print("Test 6 passed: Full board.")


print("\nAll AI V2 tests passed!")
