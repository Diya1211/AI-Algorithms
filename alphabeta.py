import math

def print_board(board):
    for row in board:
        print(" | ".join(row))
        print("-" * 10)

def is_winner(board, player):
    for row in board:
        if all(cell == player for cell in row):
            return True
    for col in range(3):
        if all(board[row][col] == player for row in range(3)):
            return True
    if all(board[i][i] == player for i in range(3)) or all(board[i][2 - i] == player for i in range(3)):
        return True
    return False

def is_full(board):
    return all(cell != ' ' for row in board for cell in row)

def get_empty_cells(board):
    return [(i, j) for i in range(3) for j in range(3) if board[i][j] == ' ']

def minimax(board, depth, is_maximizing, alpha, beta):
    if is_winner(board, 'O'):
        return 1
    if is_winner(board, 'X'):
        return -1
    if is_full(board):
        return 0

    if is_maximizing:
        max_eval = -math.inf
        for i, j in get_empty_cells(board):
            board[i][j] = 'O'
            eval = minimax(board, depth + 1, False, alpha, beta)
            board[i][j] = ' '
            max_eval = max(max_eval, eval)
            alpha = max(alpha, eval)
            if beta <= alpha:
                break
        return max_eval
    else:
        min_eval = math.inf
        for i, j in get_empty_cells(board):
            board[i][j] = 'X'
            eval = minimax(board, depth + 1, True, alpha, beta)
            board[i][j] = ' '
            min_eval = min(min_eval, eval)
            beta = min(beta, eval)
            if beta <= alpha:
                break
        return min_eval

def best_move(board):
    best_val = -math.inf
    move = None
    for i, j in get_empty_cells(board):
        board[i][j] = 'O'
        move_val = minimax(board, 0, False, -math.inf, math.inf)
        board[i][j] = ' '
        if move_val > best_val:
            best_val = move_val
            move = (i, j)
    return move

# Game loop
board = [[' ' for _ in range(3)] for _ in range(3)]
print("Tic-Tac-Toe: You are X, AI is O")

while True:
    print_board(board)
    if is_winner(board, 'O'):
        print("AI wins!")
        break
    if is_winner(board, 'X'):
        print("You win!")
        break
    if is_full(board):
        print("It's a draw!")
        break

    row = int(input("Enter row (0-2): "))
    col = int(input("Enter col (0-2): "))
    if board[row][col] != ' ':
        print("Invalid move. Try again.")
        continue
    board[row][col] = 'X'

    if not is_full(board):
        ai_move = best_move(board)
        if ai_move:
            board[ai_move[0]][ai_move[1]] = 'O'