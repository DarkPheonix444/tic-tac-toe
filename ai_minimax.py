# ai_minimax.py
from game_logic import get_empty_positions, check_winner, is_draw

def minimax(board, is_ai_turn):
    if check_winner(board, 'O'):
        return 1, None
    elif check_winner(board, 'X'):
        return -1, None
    elif is_draw(board):
        return 0, None

    if is_ai_turn:
        best_score = -float('inf')
        best_move = None
        for move in get_empty_positions(board):
            board[move] = 'O'
            score, _ = minimax(board, False)
            board[move] = ' '
            if score > best_score:
                best_score = score
                best_move = move
        return best_score, best_move
    else:
        best_score = float('inf')
        best_move = None
        for move in get_empty_positions(board):
            board[move] = 'X'
            score, _ = minimax(board, True)
            board[move] = ' '
            if score < best_score:
                best_score = score
                best_move = move
        return best_score, best_move

def get_ai_move(board):
    _, move = minimax(board, True)
    return move
