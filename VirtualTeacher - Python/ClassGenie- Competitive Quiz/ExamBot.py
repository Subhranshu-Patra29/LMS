import streamlit as st
from PIL import Image
import requests
from streamlit_lottie import st_lottie
from pathlib import Path

#########################
# Page setup
#########################

st.set_page_config(page_title="ExamGenie", page_icon=":books:", layout="wide")

#########################
# Load Lottie animations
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

local_css("D:\\MajorProject\\LMS\\VirtualTeacher - Python\\ClassGenie- Competitive Quiz\\style\\style.css")
# local_css("style/style.css")

#########################
# Load Lottie animations and image asset
#########################

lottie_bot = load_lottieurl("https://lottie.host/668636f4-92fc-4f23-bc3b-4cc4a00e3604/fNTNcqHty9.json")
lottie_main = load_lottieurl("https://lottie.host/accf15ff-6219-42b5-af4b-51d5adf09168/dUSw7cGNNG.json")
image = Image.open("D:\\MajorProject\\LMS\\VirtualTeacher - Python\\ClassGenie- Competitive Quiz\\logo-t.png")
# image = Image.open("logo-t.png")

#########################
# Sidebar Content
#########################

st.sidebar.title('🏠 ExamBot - Home')
st.sidebar.markdown("**Welcome to your practice hub! 🌟**")

st.sidebar.markdown(
    "Here you get to choose the exam you’re preparing for — JEE or NEET — and pick the subject you’d like to focus on today. Whether it’s Physics, Chemistry, or Biology/Maths or all subjects, you’re in control of what to practice.\n\n"
    "Think of this page as your launchpad: once you’ve selected your exam and subject, you’ll be ready to jump straight into a test designed to simulate the real exam environment. It’s a simple way to structure your study session and keep your preparation on track.\n\n"
    "Take a moment here to decide your focus area, and then head over to the test page when you’re ready. 🚀\n\n"
)

#########################
# Home page content
#########################

def render_homepage():
    with st.container():
        left_column, right_column = st.columns([2,1])
        with left_column:
            st.title("🚀 ExamGenie - by ClassGenie")
            st.subheader("Your Smart Gateway for Competitive Exam Preparation")
            st.write("Choose your exam and get started with personalized mock tests!")
        with right_column:
            st.image(image, width=300)


    main_dashboard()

def main_dashboard():
    with st.container():
        st.write("##")
        st_lottie(lottie_main, height=350, key="main")
        st.title("📑 ExamGenie")
        st.subheader("Hi, I am ExamBot! 🤖 :wave:")
        st.write("""
        An intelligent exam prep companion, designed to boost your competitive edge!
        - Create your personalized test library by selecting your exam and subjects.
        - Practice topic-wise or full-length quizzes tailored for JEE, NEET, or GATE.
        - Track your performance and get smarter with every test!

        Ready to challenge yourself? Start your test journey now! 🧠✨
        """)

    with st.container():
        st.write("---")
        left_column, right_column = st.columns(2)

        # File upload and processing
        with left_column:
            # Exam Options
            st.header("Choose Your Competitive Exam 🎯")

            exam = st.selectbox("Select an exam", ["Select", "JEE", "NEET", "GATE Computer Science & Information Technology", "GATE Aerospace Engineering"])

            subjects_by_exam = {
                "JEE": ["Physics", "Chemistry", "Mathematics", "All Subjects"],
                "NEET": ["Physics", "Chemistry", "Biology", "All Subjects"],
                "GATE Computer Science & Information Technology": ["All Subjects"],
                "GATE Aerospace Engineering": ["All Subjects"]
            }

            subject = None
            if exam != "Select":
                subject = st.selectbox(f"Select a subject for {exam}", ["Select"] + subjects_by_exam[exam])

            # Show 'Take Test' button only if both selections are valid
            if exam != "Select" and subject and subject != "Select":
                st.markdown("### ✅ Ready to begin?")
                if st.button("🎓 Take Test"):
                    st.success(f"Launching {exam} test for {subject}...")
                    st.session_state.exam = exam
                    st.session_state.subject = subject
                    st.switch_page("pages/test.py")
            else:
                st.info("Please select both exam and subject to proceed.")

        with right_column:
            st_lottie(lottie_bot, height=300, key="bot")

# Run the app
if __name__ == "__main__":
    render_homepage()