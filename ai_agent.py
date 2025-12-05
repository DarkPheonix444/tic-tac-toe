# ai_agent.py
import numpy as np
import random
import pickle
from game_logic import get_empty_positions

Q = {}  # Q-table

def initialize_q(state):
    if state not in Q:
        Q[state] = np.zeros(9)

def choose_action(state, epsilon=0.1):
    initialize_q(state)
    if random.uniform(0,1) < epsilon:
        empty = [i for i, x in enumerate(state) if x == ' ']
        return random.choice(empty)
    else:
        q_values = Q[state].copy()
        for i, cell in enumerate(state):
            if cell != ' ':
                q_values[i] = -np.inf
        return int(np.argmax(q_values))

def update_q(prev_state, action, reward, next_state, alpha=0.5, gamma=0.9):
    initialize_q(next_state)
    Q[prev_state][action] = Q[prev_state][action] + alpha * (
        reward + gamma * np.max(Q[next_state]) - Q[prev_state][action]
    )

def save_q_table(filename="q_table.pkl"):
    with open(filename, "wb") as f:
        pickle.dump(Q, f)

def load_q_table(filename="q_table.pkl"):
    global Q
    with open(filename, "rb") as f:
        Q = pickle.load(f)
