import streamlit as st
import subprocess
from pathlib import Path
import datetime
import json
import mariadb
from mariaDB_conn import get_Connection
from db_utils import fetch_questions

SESSION_PATH = "D:\\MajorProject\\LMS\\VirtualTeacher - Python\\user_session.json"
PROGRESS_PATH = "D:\\MajorProject\\LMS\\VirtualTeacher - Python\\ClassGenie - Progress Report\\StudentReport.py"

# Page setup
st.set_page_config(page_title="ExamGenie", page_icon=":books:", layout="wide")

# Load custom CSS
def local_css(file_name):
    css_path = Path(file_name)
    with open(css_path) as f:
        st.markdown(f"<style>{f.read()}</style>", unsafe_allow_html=True)

# Apply CSS
local_css("D:\\MajorProject\\LMS\\VirtualTeacher - Python\\ClassGenie- Competitive Quiz\\style\\test_style.css")

# Sidebar Content
st.sidebar.title('📝 Test')
st.sidebar.markdown("**This is your practice ground! 💡**")

st.sidebar.markdown(
    "On this page, you’ll attempt the questions for the subject you selected. Just like in the actual exam, you’ll answer under a time limit, but don’t worry — this is all about learning and improving.\n\nThe system will:\n\n-✅ Track your responses\n\n-✅ Record the exact time you take ⏱️\n\n-✅ Calculate your score instantly\n\n"
    "Once you finish, you can visit the progress report page to have a clear summary of your performance. This helps you understand not only how many questions you got right, but also how efficiently you answered them.\n\n"
    "Every test you take here is a step closer to mastery. Use this space to practice regularly, spot your weak areas, and build the confidence to face the real exam. Remember: practice today, progress tomorrow! ✨\n\n"
)

# Timer
if "test_started" not in st.session_state:
    st.session_state.test_started = False
if "start_time" not in st.session_state:
    st.session_state.start_time = None

start_time = datetime.datetime.now()

# Validate session state
if "exam" not in st.session_state or "subject" not in st.session_state:
    st.error("Please return to the exam selection page.")
    st.stop()

exam = st.session_state.exam
subject = st.session_state.subject

# Load user session
with open(SESSION_PATH, "r") as f:
    user_data = json.load(f)
student_name = f"{user_data.get('fname', '')} {user_data.get('lname', '')}".strip()
student_userid = user_data.get('userID')

# Start Test button
# Top-right aligned start test button
col1, col2 = st.columns([8, 2])
with col1:
    st.markdown(
        f"<h4 style='margin:0; padding:0;'>👤 {student_name}</h4>",
        unsafe_allow_html=True
    )
with col2:
    if not st.session_state.test_started:
        if st.button("▶️ Start Test"):
            st.session_state.test_started = True
            st.session_state.start_time = datetime.datetime.now()
            st.rerun()

# Start a live timer
if st.session_state.test_started and st.session_state.start_time:
    st.info("⏱️ Test started! You may now answer the questions.")

# Title
st.markdown(f"<h1 style='text-align: center;'>📝 {exam} - {subject} Test</h1>", unsafe_allow_html=True)
st.markdown("<hr class='divider'>", unsafe_allow_html=True)

# Generate mock questions
def generate_mock_questions(exam, subject):
    # Fetch questions
    qmap = {
        "JEE": {"Physics": 25, "Chemistry": 25, "Mathematics": 25, "All Subjects": 75},
        "NEET": {"Physics": 45, "Chemistry": 45, "Biology": 45, "All Subjects": 180},
        "GATE": {"All Subjects": 65}
    }

    # Load quiz data if not already
    if "quiz_data" not in st.session_state:
        count = qmap.get(exam, {}).get(subject, 10)
        quiz = fetch_questions(exam, subject, count)

        if not quiz:
            st.warning("No quiz could be generated. Please check the database.")
            st.stop()

        st.session_state.quiz_data = quiz
        st.session_state.quiz_answers = [None] * len(quiz)
        st.session_state.quiz_submitted = False

    quiz = st.session_state.quiz_data

    # Render all questions
    st.markdown("### Questions:")
    for i, q in enumerate(quiz):
        st.markdown(f"<div class='question'><strong>Q{i+1}:</strong> {q['question']}</div>", unsafe_allow_html=True)

        # Disable choosing options before starting test timer
        if not st.session_state.test_started:
            st.session_state.quiz_answers[i] = st.radio("Choose an answer:", q['options'], key=f"q{i}", index=None, disabled=True, label_visibility="collapsed")
        else:
            st.session_state.quiz_answers[i] = st.radio("Choose an answer:", q['options'], key=f"q{i}", index=None, label_visibility="collapsed")
        
        st.markdown("<hr class='question-divider'>", unsafe_allow_html=True)

    # Final Submit button
    if st.session_state.test_started:
        if not st.session_state.get("quiz_submitted"):
            if st.button("🚀 Submit Test", use_container_width=True):
                st.session_state.quiz_submitted = True
                end_time = datetime.datetime.now()
                start_time = st.session_state.start_time
                # time_taken = end_time - start_time
                # minutes = time_taken // 60
                # seconds = time_taken % 60
                score = 0
                total = len(quiz)
                correct = 0
                wrong = 0
                not_attempted = 0

                for i, ans in enumerate(st.session_state.quiz_answers):
                    correct_ans = quiz[i]["answer"]
                    if ans is None:
                        not_attempted += 1
                    elif ans == correct_ans:
                        correct += 1
                        score += 4
                    else:
                        wrong += 1
                        score -= 1

                st.markdown("### ✅ Test Completed!")
                st.success(f"🎯 Your Score: **{score} / {total * 4}**")
                st.info(f"✅ Correct: {correct} | ❌ Incorrect: {wrong} | ⏭️ Not Attempted: {not_attempted}")
                time_taken = (end_time - start_time).total_seconds()
                st.info(f"🕒 Time Taken: {time_taken} seconds")

                upload_data = (student_userid, exam, subject, score, correct, wrong, not_attempted, total, start_time, end_time, time_taken)
                uploadToMariaDB(upload_data)

        if st.session_state.get("quiz_submitted"):
            if st.button("View Report", use_container_width=True):  
                    subprocess.Popen(["streamlit", "run", PROGRESS_PATH])
                    st.success("🚀 Progress Report app is starting... (check new tab/window)")

            #TODO retake test functionality      
            # if st.button("🔁 Retake Test", use_container_width=True):
            #                 del st.session_state.quiz_data
            #                 del st.session_state.quiz_answers
            #                 del st.session_state.quiz_submitted
            #                 st.experimental_rerun()

def uploadToMariaDB(data):
    print(data)
    conn = get_Connection()
    cursor = conn.cursor()

    insert_query = "INSERT INTO test_results (user_id, exam, subject, score, correct, wrong, not_attempted, total_questions, start_time, end_time, time_taken) VALUES (?,?,?,?,?,?,?,?,?,?,?)"
    try:
        cursor.execute(insert_query, data)
        print(f"Inserted {cursor.rowcount} rows.")
        conn.commit()
        conn.close()
    except mariadb.IntegrityError as e:
            print(f"Error inserting data (might be duplicate email): {e}")
    except mariadb.Error as e:
            print(f"Error inserting data: {e}")

generate_mock_questions(exam, subject)