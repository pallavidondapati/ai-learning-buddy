import streamlit as st
import google.generativeai as genai
if "history" not in st.session_state:
    st.session_state.history = []
# --- Configuration ---
genai.configure(api_key=st.secrets["GEMINI_API_KEY"])
model = genai.GenerativeModel("gemini-flash-latest")

PERSONA = "You are Transformo, a patient and precise AI mentor who specializes in explaining Transformer architecture to learners. You use clear analogies, stay technically accurate, and encourage curiosity."

# --- Page Setup ---
st.set_page_config(page_title="AI Learning Buddy - Transformers", page_icon="🎓")
st.title("🎓 AI Learning Buddy: Transformers")

topic = "Transformers"
difficulty = st.selectbox(
    "Choose Difficulty Level",
    ["Beginner", "Intermediate", "Advanced"]
)
option = st.selectbox(
    "Choose Activity",
    [
        "Explain Concept",
        "Real-Life Example",
        "Generate Quiz",
        "Evaluate My Answer",
        "Ask Anything"
    ]
)

learner_answer = ""
if option == "Evaluate My Answer":
    learner_answer = st.text_area("Paste the quiz question and your answer here")
user_question = ""
if option == "Ask Anything":
    user_question = st.text_input("Type your question about Transformers")

if st.button("Generate"):
    if option == "Explain Concept":
        prompt = f"{PERSONA}\n\nExplain {topic} in simple language for a {difficulty} learner."
    elif option == "Real-Life Example":
        prompt = f"{PERSONA}\n\nGive one simple real-life example of {topic}, suited for a {difficulty} learner."
    elif option == "Generate Quiz":
        prompt = f"{PERSONA}\n\nCreate 5 MCQs on {topic} with answers, at a {difficulty} difficulty level."
    elif option == "Evaluate My Answer":
        if learner_answer == "":
            st.warning("Please paste the question and your answer first.")
            st.stop()
        prompt = f"{PERSONA}\n\nA learner is being quizzed on {topic}. Here is the question and their answer: {learner_answer}\n\nEvaluate if it's correct and give constructive feedback, at a {difficulty} level."
    else:
        if user_question == "":
            st.warning("Please type your question first.")
            st.stop()
        prompt = f"{PERSONA}\n\nThe learner has a question about {topic}: {user_question}\n\nAnswer clearly, at a {difficulty} level."
    response = model.generate_content(prompt)
    st.session_state.history.append({"activity": option, "response": response.text})
    st.write(response.text)
    if len(st.session_state.history) > 1:
        with st.expander("Conversation history"):
            for i, turn in enumerate(st.session_state.history[:-1]):
                st.markdown(f"**{turn['activity']}**")
                st.write(turn['response'])