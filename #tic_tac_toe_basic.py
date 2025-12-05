# tic_tac_toe_basic.py

# Initialize empty board
board = [' ' for _ in range(9)]

def print_board():
    print()
    for i in range(3):
        print(f" {board[3*i]} | {board[3*i+1]} | {board[3*i+2]} ")
        if i < 2:
            print("---|---|---")
    print()

def check_winner(player):
    # All possible winning combinations
    win_combinations = [
        [0, 1, 2], [3, 4, 5], [6, 7, 8],  # rows
        [0, 3, 6], [1, 4, 7], [2, 5, 8],  # columns
        [0, 4, 8], [2, 4, 6]              # diagonals
    ]
    for combo in win_combinations:
        if all(board[pos] == player for pos in combo):
            return True
    return False

def is_draw():
    return all(space != ' ' for space in board)

def make_move(position, player):
    if board[position] == ' ':
        board[position] = player
        return True
    else:
        print("❌ Invalid move, position already taken.")
        return False

def play_game():
    current_player = 'X'
    print_board()

    while True:
        try:
            pos = int(input(f"Player {current_player}, choose position (1-9): ")) - 1
        except ValueError:
            print("Enter a valid number!")
            continue

        if pos < 0 or pos > 8:
            print("Position out of range! Try 1–9.")
            continue

        if make_move(pos, current_player):
            print_board()
            
            if check_winner(current_player):
                print(f"🎉 Player {current_player} wins!")
                break
            elif is_draw():
                print("🤝 It's a draw!")
                break

            # Switch player
            current_player = 'O' if current_player == 'X' else 'X'

if __name__ == "__main__":
    play_game()
