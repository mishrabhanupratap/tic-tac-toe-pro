
from time import perf_counter
from game_logic import check_winner
from ai_v2 import minimax, get_available_moves


# Original Minimax without pruning
def normal_minimax(board, depth, is_maximizing):

    winner = check_winner(board)

    if winner == "O":
        return 10 - depth

    if winner == "X":
        return depth - 10

    if " " not in board:
        return 0

    scores = []

    for move in get_available_moves(board):

        board[move] = "O" if is_maximizing else "X"

        score = normal_minimax(
            board, depth + 1, not is_maximizing
        )

        board[move] = " "

        scores.append(score)

    return max(scores) if is_maximizing else min(scores)


# Compare both algorithms
def run_benchmark():

    board = [
        " ", " ", " ",
        " ", "X", " ",
        " ", " ", " "
    ]

    original_board = board.copy()

    start = perf_counter()
    normal_score = normal_minimax(board, 0, True)
    normal_time = perf_counter() - start

    assert board == original_board

    start = perf_counter()
    optimized_score = minimax(board, 0, True)
    optimized_time = perf_counter() - start

    assert board == original_board
    assert normal_score == optimized_score

    improvement = (
        (normal_time - optimized_time)
        / normal_time
    ) * 100

    print("Minimax Performance Test")
    print("-" * 35)

    print(f"Normal Minimax: {normal_time:.6f} seconds")
    print(f"Alpha-beta:     {optimized_time:.6f} seconds")

    print(f"\nNormal score:    {normal_score}")
    print(f"Optimized score: {optimized_score}")

    print(f"\nTime reduction: {improvement:.2f}%")
    print("Both algorithms return the same score.")
    print("Benchmark completed!")


if __name__ == "__main__":
    run_benchmark()
