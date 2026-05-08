import streamlit as st
import pandas as pd
import random

# Page Config
st.set_page_config(
    page_title="Cerebro Challenge",
    page_icon="🧠",
    layout="centered"
)

# Title
st.title("🧠 Cerebro Challenge")
st.subheader("Learn • Test • Improve")

# Load dataset
data = pd.read_csv("quiz.csv", sep=None, engine="python")

# Sidebar
st.sidebar.header("Quiz Settings")

# Select filters
topic = st.sidebar.selectbox(
    "Choose Topic",
    data["topic"].unique()
)

difficulty = st.sidebar.selectbox(
    "Choose Difficulty",
    data["difficulty"].unique()
)

# Filter data
filtered = data[
    (data["topic"] == topic) &
    (data["difficulty"] == difficulty)
]

# Check availability
if len(filtered) == 0:
    st.warning("No questions available for selected topic/difficulty.")
    st.stop()

# Store 10 questions (without reshuffling)
if "questions" not in st.session_state:
    st.session_state.questions = filtered.sample(
        min(10, len(filtered))
    )

questions = st.session_state.questions

score = 0
answers = {}

st.write("# Answer the Questions #")

# Display questions
for idx, (i, row) in enumerate(questions.iterrows(), start=1):

    st.write(f"### Q{idx}. {row['question']}")

    # Options dictionary
    options = {
        "A": row["A"],
        "B": row["B"],
        "C": row["C"],
        "D": row["D"]
    }

    # Shuffle options only once
    if f"options_{i}" not in st.session_state:
        keys = list(options.keys())
        random.shuffle(keys)
        st.session_state[f"options_{i}"] = keys

    option_keys = st.session_state[f"options_{i}"]
    option_values = [options[k] for k in option_keys]

    # Radio buttons
    user_choice = st.radio(
        "Choose your answer:",
        option_values,
        index=None,
        key=f"q_{i}"
    )

    answers[i] = (
        user_choice,
        options,
        row["answer"]
    )

# Submit Quiz
if st.button("✅ Submit Quiz"):

    st.write("## 📊 Results")

    for idx, (i, (user_choice, options, correct_key)) in enumerate(
        answers.items(),
        start=1
    ):

        correct_answer = options[correct_key]

        if user_choice == correct_answer:
            score += 1
            st.success(f"Q{idx}: Correct ✅")
        else:
            st.error(
                f"Q{idx}: Wrong ❌ | Correct Answer: {correct_answer}"
            )

    # Final Score
    st.write("---")
    st.write(f"#  Final Score: {score}/{len(questions)}")

    # Performance Message
    if score <= 3:
        st.warning("Level Recommendation: Easy")
        st.write("Keep practicing to improve your fundamentals.")

    elif score <= 7:
        st.info(" Level Recommendation: Medium")
        st.write("Good job! You're improving well.")

    else:
        st.success(" Level Recommendation: Hard")
        st.write("Excellent performance! You're doing great.")

# Start New Quiz
if st.button(" Start New Quiz"):

    st.session_state.clear()
    st.rerun()