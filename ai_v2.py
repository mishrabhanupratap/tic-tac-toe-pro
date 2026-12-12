
import random
from game_logic import check_winner


# Find all empty positions
def get_available_moves(board):
    return [
        position
        for position in range(9)
        if board[position] == " "
    ]


# Minimax with alpha-beta pruning
def minimax(
    board,
    depth,
    is_maximizing,
    alpha=float("-inf"),
    beta=float("inf")
):

    winner = check_winner(board)

    if winner == "O":
        return 10 - depth

    if winner == "X":
        return depth - 10

    if " " not in board:
        return 0

    # AI tries to maximize the score
    if is_maximizing:

        best_score = float("-inf")

        for move in get_available_moves(board):

            board[move] = "O"

            score = minimax(
                board, depth + 1, False, alpha, beta
            )

            board[move] = " "

            best_score = max(best_score, score)

            alpha = max(alpha, best_score)

            if beta <= alpha:
                break

        return best_score

    # Human tries to minimize the score
    else:

        best_score = float("inf")

        for move in get_available_moves(board):

            board[move] = "X"

            score = minimax(
                board, depth + 1, True, alpha, beta
            )

            board[move] = " "

            best_score = min(best_score, score)

            beta = min(beta, best_score)

            if beta <= alpha:
                break

        return best_score


# Find the best possible move
def find_best_move(board):

    if check_winner(board) is not None:
        return None

    best_score = float("-inf")
    best_moves = []

    for move in get_available_moves(board):

        board[move] = "O"

        score = minimax(board, 0, False)

        board[move] = " "

        if score > best_score:

            best_score = score
            best_moves = [move]

        elif score == best_score:

            best_moves.append(move)

    if not best_moves:
        return None

    return random.choice(best_moves)


# Select AI difficulty
def get_ai_move(board, difficulty="hard"):

    difficulty = difficulty.lower()

    if difficulty not in ("easy", "medium", "hard"):
        raise ValueError("Invalid difficulty level")

    if check_winner(board) is not None:
        return None

    available_moves = get_available_moves(board)

    if not available_moves:
        return None

    # Easy: random moves
    if difficulty == "easy":
        return random.choice(available_moves)

    # Medium: random or optimal moves
    elif difficulty == "medium":

        if random.random() < 0.5:
            return random.choice(available_moves)

        return find_best_move(board)

    # Hard: optimal moves
    else:
        return find_best_move(board)


# Test the AI
if __name__ == "__main__":

    board = [
        "O", "O", " ",
        "X", "X", " ",
        "X", " ", " "
    ]

    original_board = board.copy()

    move = find_best_move(board)

    print("Best move:", move)
    print("Expected move: 2")
    print("Board unchanged:", board == original_board)

    assert move == 2
    assert board == original_board

    print("AI test passed!")
