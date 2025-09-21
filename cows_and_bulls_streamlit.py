import streamlit as st
import random

st.set_page_config(page_title="Cows and Bulls", layout="centered")
st.title("🐄 Cows and Bulls 🐂")

# ---- session state defaults ----
if "secret_code" not in st.session_state:
    digits = list("0123456789")
    random.shuffle(digits)
    st.session_state.secret_code = digits[:4]

if "history" not in st.session_state:
    st.session_state.history = []

if "guess_input" not in st.session_state:
    st.session_state.guess_input = ""

if "last_message" not in st.session_state:
    st.session_state.last_message = ""  

if "won" not in st.session_state:
    st.session_state.won = False

if "last_cows" not in st.session_state:
    st.session_state.last_cows = 0

# ---- helper functions ----
def new_game():
    digits = list("0123456789")
    random.shuffle(digits)
    st.session_state.secret_code = digits[:4]
    st.session_state.history = []
    st.session_state.guess_input = ""
    st.session_state.last_message = ""
    st.session_state.won = False
    st.session_state.last_cows = 0

def check_guess():
    guess = st.session_state.guess_input.strip()
    # validation
    if len(guess) != 4 or not guess.isdigit() or len(set(guess)) != 4:
        st.session_state.last_message = "❌ Invalid input — enter 4 unique digits."
        return

    cows = 0
    bulls = 0
    secret = st.session_state.secret_code

    for i in range(4):
        if guess[i] in secret:      # digit exists
            bulls += 1
            if guess[i] == secret[i]:   # same position too
                cows += 1

    res_text = f"Cows: {cows}, Bulls: {bulls}"
    st.session_state.history.append((guess, res_text))
    st.session_state.last_message = f"Result — {res_text}"
    st.session_state.last_cows = cows

    if cows == 4:
        st.session_state.won = True
        st.session_state.last_message = f"🎉 You guessed it! Secret: {''.join(secret)}"

    # clear input
    st.session_state.guess_input = ""

# ---- UI ----
col1, col2 = st.columns([3,1])
with col1:
    st.markdown("**Enter your guess below**")
with col2:
    if st.button("New Game"):
        new_game()

st.text_input("Enter 4-digit guess (no repeats):", key="guess_input")
st.button("Check Guess", on_click=check_guess)

# show last message
if st.session_state.last_message:
    st.info(st.session_state.last_message)

# show history
if st.session_state.history:
    st.subheader("Your Guesses")
    for g, r in st.session_state.history:
        st.write(f"{g} → {r}")

# ---- animations and progress ----
if st.session_state.won:
    st.balloons()   # 🎈 balloons when win
else:
    if st.session_state.history:
        st.snow()   # ❄️ snow when wrong

# progress bar based on cows
if st.session_state.history and not st.session_state.won:
    st.subheader("Progress toward the secret code:")
    progress = st.session_state.last_cows / 4.0
    st.progress(progress)
