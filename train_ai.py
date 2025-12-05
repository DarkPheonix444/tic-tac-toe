# train_ai.py
from game_logic import init_board, check_winner, is_draw
from ai_agent import choose_action, update_q, Q, save_q_table
import random

def get_reward(board, player):
    if check_winner(board, player):
        return 1
    elif check_winner(board, 'X' if player=='O' else 'O'):
        return -1
    elif is_draw(board):
        return 0  # 0 for draw
    else:
        return 0

episodes = 1000000  # Number of self-play games

for episode in range(episodes):
    board = init_board()
    state = tuple(board)
    done = False
    current_player = 'O'

    while not done:
        action = choose_action(state,epsilone = max(0.05, 1 - episode/40000))
        board[action] = current_player
        next_state = tuple(board)

        reward = get_reward(board, current_player)
        update_q(state, action, reward, next_state)

        state = next_state

        if reward != 0 or is_draw(board):
            done = True
        else:
            current_player = 'X' if current_player == 'O' else 'O'

print("✅ Training completed!")
save_q_table()
