import streamlit as st
from backend import explain_topic, summarize_text, quiz_from_topic

st.title("AI Study Assistant")

st.write("Select a mode and ask any study-related question.")

mode = st.radio("Choose a mode:", ["Explain", "Summarize", "Quiz"])

# One input box for all modes (simpler for you and for demo)
user_input = st.text_area(
    "Enter your topic, question, or notes:",
    height=150,
    placeholder=(
        "Examples:\n"
        "- cloud computing\n"
        "- Explain operating system\n"
        "- Paste a paragraph on AI to summarize\n"
        "- operating system (for quiz)"
    )
)

if st.button("Submit"):
    if user_input.strip():
        if mode == "Explain":
            answer = explain_topic(user_input)
            st.write("### Explanation:")
            st.write(answer)

        elif mode == "Summarize":
            answer = summarize_text(user_input)
            st.write("### Summary:")
            st.write(answer)

        elif mode == "Quiz":
            answer = quiz_from_topic(user_input)
            st.write("### Quiz (5 questions with answers):")
            st.write(answer)
    else:
        st.warning("Please type something first.")
