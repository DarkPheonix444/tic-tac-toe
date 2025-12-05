# game_logic.py

# Initialize empty board
def init_board():
    return [' ' for _ in range(9)]

def print_board(board):
    print()
    for i in range(3):
        print(f" {board[3*i]} | {board[3*i+1]} | {board[3*i+2]} ")
        if i < 2:
            print("---|---|---")
    print()

def make_move(board, position, player):
    if board[position] == ' ':
        board[position] = player
        return True
    else:
        return False

def check_winner(board, player):
    win_combinations = [
        [0,1,2],[3,4,5],[6,7,8],  # rows
        [0,3,6],[1,4,7],[2,5,8],  # columns
        [0,4,8],[2,4,6]           # diagonals
    ]
    for combo in win_combinations:
        if all(board[pos] == player for pos in combo):
            return True
    return False

def is_draw(board):
    return all(space != ' ' for space in board)

def get_empty_positions(board):
    return [i for i, x in enumerate(board) if x == ' ']
