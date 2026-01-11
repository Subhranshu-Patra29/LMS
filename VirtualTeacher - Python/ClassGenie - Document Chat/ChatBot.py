import requests
import streamlit as st
from streamlit_lottie import st_lottie
from PIL import Image
from pathlib import Path

#########################
# Import backend logic (no-embeddings based)
#########################

import scho_backend as backend

#########################
# Streamlit page setup
#########################

st.set_page_config(page_title="ClassGenie", page_icon=":books:", layout="wide", initial_sidebar_state="expanded")

#########################
# Load Lottie animations from a given URL
#########################

def load_lottieurl(url):
    r = requests.get(url)
    if r.status_code != 200:
        return None
    return r.json()

#########################
# Load local CSS for additional styling
#########################

def local_css(file_name):
    css_path = Path(__file__).parent / file_name
    with open(css_path) as f:
        st.markdown(f"<style>{f.read()}</style>", unsafe_allow_html=True)

#########################
# Apply custom styling
#########################

local_css("D:\\MajorProject\\LMS\\VirtualTeacher - Python\\ClassGenie - Document Chat\\style\\style.css")
# local_css("style/style.css")

#########################
# Load Lottie animations and image asset
#########################

lottie_bot = load_lottieurl("https://lottie.host/668636f4-92fc-4f23-bc3b-4cc4a00e3604/fNTNcqHty9.json")
lottie_main = load_lottieurl("https://lottie.host/accf15ff-6219-42b5-af4b-51d5adf09168/dUSw7cGNNG.json")
image = Image.open("D:\\MajorProject\\LMS\\VirtualTeacher - Python\\ClassGenie - Document Chat\\logo-t.png")
# image = Image.open("logo-t.png")

#########################
# Initialize backend and load any saved document chunks
#########################

backend.load_chunks_from_disk()

#########################
# Sidebar content
#########################

st.sidebar.title('🤖🎓EduBot')
st.sidebar.markdown("**Chatbot for personalized teaching**")

st.sidebar.markdown(
    "EduBot🤖🎓 is a chatbot for students and teachers. It uses Large Language Models (LLMs) and modern RAG techniques to retrieve relevant information and generate responses.\n\n"
    "EduBot can answer questions from documents stored in the knowledge base 📚. Users can add, delete, and define which files are used to enrich EduBot's knowledge.\n\n"
    "Users can save information about themselves in 👤User Profile, so that EduBot can tailor its responses.\n\n"
)

# Model Selection
with st.sidebar:
        container = st.sidebar.container(border=True)
        
        with st.expander("Settings | Retrieval Mode", expanded=False):
            retriever_mode = st.radio(
                "Choose retrieval mode:",
                options=["Keyword-based Chunk Retrieval", "RAPTOR-based Retrieval"],
                index=1,
                help="Choose how EduBot retrieves context from your uploaded documents.\n- Keyword-based Chunk Retrieval: Finds text chunks using semantic similarity or keywords.\n- RAPTOR-based Retrieval: Uses hierarchical clustering + tree search for better context selection.",
            )

        with st.expander("Settings | Model Selection", expanded=False):
            model_choice = st.radio(
                "Choose LLM for EduBot🤖",
                options=["Llama 3.2:3b", "Gemma3:4b", "Gemma3:1b"],
                index=1,
                help="Select the Large Language Model (LLM) EduBot will use for answering.\n- Gemini 2.0 Flash: Fast, general-purpose model.\n- Llama 3.2:3b: Lightweight open-source model for reasoning.\n- Gemma3:4b: Balanced model with higher accuracy.\n- Gemma3:1b: Smaller model, efficient for quick responses.",
            )

# Map UI choice to backend keyword
model_map = {
    "Gemini 2.0 Flash": "gemini",
    "Gemma3:4b": "gemma34",
    "Gemma3:1b": "gemma31",
    "Llama 3.2:3b": "llama"
}
selected_model = model_map[model_choice]

retriever_map = {
    "Keyword-based Chunk Retrieval": "keyword",
    "RAPTOR-based Retrieval": "raptor"
}
selected_retriever = retriever_map[retriever_mode]

#########################
# Raptor Settings
#########################

#########################
# Home page content
#########################

def render_homepage():
    with st.container():
        left_column, right_column = st.columns([2,1])
        with left_column:
            st.title("🎓 ClassGenie - Chat with Documents!")
            st.write("Your AI-Powered Companion for Smarter, Faster Knowledge Discovery.")
            st.write("Upload multiple documents and start a chat about their content.")
        with right_column:
            st.image(image, width=300)


    main_dashboard()

#########################
# Main dashboard view
#########################

def main_dashboard():
    with st.container():
        st.write("##")
        st_lottie(lottie_main, height=350, key="main")
        st.title("📑 ClassGenie")
        st.subheader("Hi, I am SchoBot! 🤖 :wave:")
        st.write("""
        An adaptive learning tool, here to personalize the learning experience for you.
        - Build your own digital library by uploading books to your shelf.
        - Ask me anything, and I'll fetch answers directly from your collection!
        - Easy and Fun way to learn!

        Sounds interesting? Try now!!!
        """)

    if st.session_state.get("uploaded") or st.session_state.get("uploaded_files_info"):
        st.write("---")
        st.subheader("What would you like to do now?")

        col1, col2 = st.columns(2)
        with col1:
            if st.button("🤖 Ask Doubts in Chat"):
                st.session_state.view = "chat"
        with col2:
            if st.button("📝 Generate Quiz & Take Test"):
                st.session_state.view = "quiz"

    # Route to selected view
    if st.session_state.get("view") == "chat":
        render_chat_ui()
    elif st.session_state.get("view") == "quiz":
        render_quiz_ui()

#########################
# Chatting UI
#########################

def render_chat_ui():
    if "messages" not in st.session_state:
        st.session_state.messages = []

    for message in st.session_state.messages:
        with st.chat_message(message["role"]):
            st.markdown(message["content"])

    if prompt := st.chat_input("Ask your question?"):
        st.chat_message("user").markdown(prompt)
        st.session_state.messages.append({"role": "user", "content": prompt})

        response = backend.answer_user_query(prompt, model_choice=selected_model)

        with st.chat_message("assistant"):
            st.markdown(response)
        st.session_state.messages.append({"role": "assistant", "content": response})

#########################
# QUIZ UI
#########################

def render_quiz_ui():
    st.subheader("📝 Quiz Mode")
    st.write("Test your knowledge based on uploaded content.")

    if "quiz_data" not in st.session_state:
        quiz = backend.generate_quiz_from_chunks(num_questions=5)
        if not quiz:
            st.warning("No quiz could be generated. Please check your document content.")
            return
        st.session_state.quiz_data = quiz
        st.session_state.quiz_score = 0
        st.session_state.quiz_answers = [None] * len(quiz)

    quiz = st.session_state.quiz_data

    for i, q in enumerate(quiz):
        st.markdown(f"**Q{i+1}:** {q['question']}")
        user_ans = st.radio("Choose an answer:", q['options'], key=f"q{i}", index=None)
        
        if st.button(f"Submit", key=f"submit{i}"):
            correct_ans = q['answer']
            st.session_state.quiz_answers[i] = user_ans

            if user_ans == correct_ans:
                st.success("✅ Correct!")
                st.session_state.quiz_score += 1
            else:
                st.error(f"❌ Incorrect. Correct answer: {correct_ans}")

    if all(ans is not None for ans in st.session_state.quiz_answers):
        st.markdown("### ✅ Quiz Completed")
        st.markdown(f"**Your Score: {st.session_state.quiz_score}/{len(quiz)}**")
        if st.button("🔁 Retake Quiz"):
            del st.session_state.quiz_data
            del st.session_state.quiz_answers
            del st.session_state.quiz_score

# Run the app
if __name__ == "__main__":
    render_homepage()


st.sidebar.write("Autor: [Subhranshu Patra](https://github.com/Subhranshu-Patra29)")

st.sidebar.write("Source Code available [here](https://github.com/Subhranshu-Patra29/edubot)")

# TODO
# 1. Add timer for quiz
# 2. Progress from previous quiz