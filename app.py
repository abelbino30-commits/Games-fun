import streamlit as st
import random

st.set_page_config(page_title="Board Games Hub", page_icon="🎮", layout="centered")

st.title("🎮 Board Games Hub")
st.write("A simple multi-game app with tabs for Carrom, Ludo, Chess, and Snake & Ladder.")

tab1, tab2, tab3, tab4 = st.tabs(["Carrom", "Ludo", "Chess", "Snake & Ladder"])

# -------------------- CARROM --------------------
with tab1:
    st.header("Carrom")
    st.write("This is a basic carrom game placeholder.")
    striker_power = st.slider("Striker Power", 1, 10, 5)
    shot_angle = st.slider("Shot Angle", 0, 180, 90)
    if st.button("Shoot Carrom", key="carrom_shot"):
        score = random.randint(0, 10)
        st.success(f"You shot with power {striker_power} at angle {shot_angle}. Score: {score}")

# -------------------- LUDO --------------------
with tab2:
    st.header("Ludo")
    st.write("Roll the dice and move your token.")
    if "ludo_pos" not in st.session_state:
        st.session_state.ludo_pos = 0

    def ludo_move():
        dice = random.randint(1, 6)
        st.session_state.ludo_pos += dice
        if st.session_state.ludo_pos > 57:
            st.session_state.ludo_pos -= dice
            st.info(f"Rolled {dice}. You need exact move to finish.")
        else:
            st.success(f"Rolled {dice}. Token moved to {st.session_state.ludo_pos}.")

    st.metric("Token Position", st.session_state.ludo_pos)
    if st.button("Roll Ludo Dice", key="ludo_roll"):
        ludo_move()

    if st.button("Reset Ludo", key="ludo_reset"):
        st.session_state.ludo_pos = 0
        st.rerun()

# -------------------- CHESS --------------------
with tab3:
    st.header("Chess")
    st.write("Basic chess board view and move counter.")

    board = [
        ["♜", "♞", "♝", "♛", "♚", "♝", "♞", "♜"],
        ["♟", "♟", "♟", "♟", "♟", "♟", "♟", "♟"],
        ["·", "·", "·", "·", "·", "·", "·", "·"],
        ["·", "·", "·", "·", "·", "·", "·", "·"],
        ["·", "·", "·", "·", "·", "·", "·", "·"],
        ["·", "·", "·", "·", "·", "·", "·", "·"],
        ["♙", "♙", "♙", "♙", "♙", "♙", "♙", "♙"],
        ["♖", "♘", "♗", "♕", "♔", "♗", "♘", "♖"],
    ]

    st.write("Current board:")
    for row in board:
        st.write(" ".join(row))

    if "chess_moves" not in st.session_state:
        st.session_state.chess_moves = 0

    if st.button("Make Chess Move", key="chess_move"):
        st.session_state.chess_moves += 1
        st.info(f"Move count: {st.session_state.chess_moves}")

    if st.button("Reset Chess", key="chess_reset"):
        st.session_state.chess_moves = 0
        st.rerun()

# -------------------- SNAKE & LADDER --------------------
with tab4:
    st.header("Snake & Ladder")
    st.write("Reach 100 first!")

    ladders = {4: 25, 13: 46, 33: 49, 42: 63, 50: 69, 62: 81, 74: 92}
    snakes = {27: 5, 40: 3, 43: 18, 54: 31, 66: 45, 76: 58, 99: 41}

    if "player_pos" not in st.session_state:
        st.session_state.player_pos = 1
    if "computer_pos" not in st.session_state:
        st.session_state.computer_pos = 1
    if "snake_msg" not in st.session_state:
        st.session_state.snake_msg = ""

    def move(pos):
        dice = random.randint(1, 6)
        new_pos = pos + dice
        msg = f"Rolled {dice}. "

        if new_pos > 100:
            return pos, msg + "Stayed same because move exceeds 100."

        if new_pos in ladders:
            msg += f"Ladder! {new_pos} → {ladders[new_pos]}"
            new_pos = ladders[new_pos]
        elif new_pos in snakes:
            msg += f"Snake! {new_pos} → {snakes[new_pos]}"
            new_pos = snakes[new_pos]
        else:
            msg += f"Moved to {new_pos}"

        return new_pos, msg

    col1, col2 = st.columns(2)
    with col1:
        st.metric("You", st.session_state.player_pos)
    with col2:
        st.metric("Computer", st.session_state.computer_pos)

    if st.button("Roll Dice", key="snake_roll"):
        p, pmsg = move(st.session_state.player_pos)
        st.session_state.player_pos = p

        if p == 100:
            st.success("You won!")
        else:
            c, cmsg = move(st.session_state.computer_pos)
            st.session_state.computer_pos = c
            st.session_state.snake_msg = f"Your turn: {pmsg}\nComputer turn: {cmsg}"
            st.markdown(st.session_state.snake_msg)

    if st.button("Restart Snake & Ladder", key="snake_reset"):
        st.session_state.player_pos = 1
        st.session_state.computer_pos = 1
        st.session_state.snake_msg = ""
        st.rerun()
