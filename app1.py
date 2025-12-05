# app.py
import streamlit as st
from game_logic import init_board, make_move, check_winner, is_draw
from ai_minimax import get_ai_move

# --- CSS for bigger buttons ---
st.markdown("""
<style>
.stButton>button {
    height: 80px;
    width: 80px;
    font-size: 40px;
    margin: 2px;
}
</style>
""", unsafe_allow_html=True)

# --- App title ---
st.title("🎮 Tic Tac Toe vs AI (Unbeatable)")

# --- Initialize session state ---
if 'board' not in st.session_state:
    st.session_state.board = init_board()
if 'message' not in st.session_state:
    st.session_state.message = ""

def reset_game():
    st.session_state.board = init_board()
    st.session_state.message = ""

def play_move(pos):
    if st.session_state.message != "":
        return  # game over

    if st.session_state.board[pos] == ' ':
        st.session_state.board[pos] = 'X'  # player move

        # check if player wins
        if check_winner(st.session_state.board, 'X'):
            st.session_state.message = "🎉 You win!"
            return
        elif is_draw(st.session_state.board):
            st.session_state.message = "🤝 Draw!"
            return

        # AI move
        ai_pos = get_ai_move(st.session_state.board)
        st.session_state.board[ai_pos] = 'O'

        # check if AI wins
        if check_winner(st.session_state.board, 'O'):
            st.session_state.message = "🤖 AI wins!"
        elif is_draw(st.session_state.board):
            st.session_state.message = "🤝 Draw!"

# --- Draw board ---
for i in range(3):
    cols = st.columns(3)
    for j in range(3):
        idx = i*3 + j
        cols[j].button(
            st.session_state.board[idx] if st.session_state.board[idx]!=' ' else " ",
            key=f"button_{idx}",
            on_click=play_move,
            args=(idx,)
        )

st.write(st.session_state.message)

if st.button("🔄 Reset"):
    reset_game()
