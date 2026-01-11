import streamlit as st
import json
import pandas as pd
import requests
from streamlit_lottie import st_lottie
import streamlit.components.v1 as components

#########################
# Load Lottie animations from a given URL
#########################

def load_lottieurl(url):
    r = requests.get(url)
    if r.status_code != 200:
        return None
    return r.json()

lottie_bot = load_lottieurl("https://lottie.host/668636f4-92fc-4f23-bc3b-4cc4a00e3604/fNTNcqHty9.json")
lottie_main = load_lottieurl("https://lottie.host/accf15ff-6219-42b5-af4b-51d5adf09168/dUSw7cGNNG.json")

#########################
# --- Load JSON data ---
#########################

SUBTOPICSPATH = "D:\\MajorProject\\LMS\\VirtualTeacher - Python\\ClassGenie - Personalized Learning Path\\subtopics.json"
with open(SUBTOPICSPATH, "r") as f:
    data = json.load(f)

#########################
# --- Set page configuration ---
#########################

st.set_page_config(page_title="Personalized Learning Path", page_icon="📚", layout="centered", initial_sidebar_state="expanded", menu_items={'Get Help':None, 'Report a Bug':None, 'About':None})

#########################
# SIDEBAR CONFIG
#########################

with st.sidebar:
    st.header("🗺️🛣️ Personalized Learning RoadMap")
    st.sidebar.markdown("**Your personalized guide to smarter learning! 🚀**")
    st.sidebar.markdown(
    "This page helps you chart a clear and customized roadmap for your studies. "
    "Select your subjects, topics, and subtopics to generate a learning path tailored to your goals. "
    "You’ll see structured steps, recommended order of study, and progress indicators to keep you on track. \n\n"
    "Our system adapts your roadmap based on completed subtopics and performance insights, ensuring you focus on areas that need the most attention. "
    "With this roadmap, you can visualize your journey, plan smarter, and achieve steady growth — one milestone at a time. 🌟"
)
    st.write(
        """
        - Mark only the **subtopics you've completed**.
        - Tab 1: Selection (editable table).
        - Tab 2: Visualization (left = scrollable progress list, right = milestone timeline).
        """
    )
    st.caption("Tip: Use the Selection tab first to mark completed subtopics.")

#########################
# --- Apply dark theme using CSS ---
#########################

st.markdown(
    """
    <style>
    body {
        background-color: #0E1117;
        color: #FFFFFF;
    }
    .stButton>button {
        background-color: #1E2A38;
        color: #FFFFFF;
    }
    .stSelectbox>div>div>div>select {
        background-color: #1E2A38;
        color: #FFFFFF;
    }
    </style>
    """, unsafe_allow_html=True
)

#########################
# PAGE LAYOUT
#########################

left_column, right_column = st.columns([2,1])
with left_column:
            st.title("📚 Personalized Learning RoadMap Generator")
            st.write("Select a subject, chapters in that subject and then select the topics which you have completed.")
            st.write("Our application will craft out the best possible learning roadmap for you as per your needs and personalization.")
with right_column:
            st_lottie(lottie_main, height=350, key="main")

# Ensure a place to store per-subject progress
if "progress" not in st.session_state:
    st.session_state["progress"] = {}  # structure: { subject: { topic: DataFrame } }

#########################
# TABBED VISUALS
#########################

tab1, tab2 = st.tabs(["📘 Subject Selection", "🛤️ Learning Path"])
st.markdown("""
    <style>
    /* Add space above the tab buttons */
    .stTabs {
        margin-top: 35px;
    }
    /* Tab container spacing */
    .stTabs [data-baseweb="tab-list"] {
        gap: 16px;
        justify-content: center;
    }
    /* Default tab style (inactive) */
    .stTabs [data-baseweb="tab"] {
        font-size: 18px;
        font-weight: 600;
        color: #2E86C1;
        background-color: #ffffff;
        border: 2px solid #2E86C1;
        border-radius: 25px;
        padding: 8px 20px;
        transition: all 0.3s ease;
    }
    /* Hover effect */
    .stTabs [data-baseweb="tab"]:hover {
        background-color: #EBF5FB;
        cursor: pointer;
    }
    /* Active tab style */
    .stTabs [aria-selected="true"] {
        background-color: #2E86C1 !important;
        color: white !important;
        border: 2px solid #2E86C1 !important;
    }
    </style>
""", unsafe_allow_html=True)

with tab1:
    col1, col2 = st.columns(2)
    with col1:
        subject = st.selectbox("Choose Subject", list(data.keys()))
    with col2:
        if subject:
            if subject not in st.session_state["progress"]:
                st.session_state["progress"][subject] = {}
            topics = list(data[subject].keys())
            topic = st.selectbox("Choose Topic", topics)

    if topic:
            st.subheader(f"Mark completed subtopics for **{topic}**")

            # Create editable progress table
            subtopics = data[subject][topic]
            df = pd.DataFrame({
                "Subtopic": subtopics,
                "Completed": [False] * len(subtopics)
            })

            # Use session state to persist selections
            if topic not in st.session_state:
                st.session_state[topic] = df

            # editable table - user checks Completed column
            edited_df = st.data_editor(st.session_state[topic], hide_index=True, use_container_width=True, key=f"editor_{subject}_{topic}")
            # normalize booleans (sometimes returned as 'True'/'False' strings)
            edited_df["Completed"] = edited_df["Completed"].astype(bool)
            st.session_state["progress"][subject][topic] = edited_df

            completed_subtopics = edited_df[edited_df["Completed"]]["Subtopic"].tolist()
            
            # Reset roadmap generation if subject or topic changes
            if "last_subject" not in st.session_state:
                st.session_state["last_subject"] = subject
            if "last_topic" not in st.session_state:
                st.session_state["last_topic"] = topic

            if st.session_state["last_subject"] != subject or st.session_state["last_topic"] != topic:
                st.session_state["roadmap_generated"] = False
                st.session_state["roadmap_data"] = None

            # Update stored values
            st.session_state["last_subject"] = subject
            st.session_state["last_topic"] = topic
            
            # quick actions
            cola, colb, colc = st.columns([1,1,2])
            with cola:
                if st.button("Mark all completed"):
                    st.session_state[topic]["Completed"] = True
                    st.rerun()
            with colb:
                if st.button("Clear all"):
                    st.session_state[topic]["Completed"] = False
                    st.rerun()

            # Calculate topic progress
            completed_count = edited_df["Completed"].sum()
            total = len(edited_df)
            percent = (completed_count / total) * 100 if total > 0 else 0
            st.progress(percent/100, text=f"{percent:.0f}% completed")

with tab2:
    
    col1, col2 = st.columns(2)

    # Column 1: Progress Bars
    with col1:
            st.subheader("📊 Topic Progress")

            # Build HTML for scrollable area
            html_parts = [
                "<!doctype html><html><head><meta charset='utf-8'>",
                "<style>",
                "  body{font-family:Inter, Arial, sans-serif;background:transparent;color:#E6EEF8;margin:0;padding:0}",
                "  .container{height:380px; width:315px; overflow-y:auto; padding:12px;}",
                "  .topic{background:#0F1724; border:1px solid #1F2937; padding:12px; border-radius:8px; margin-bottom:10px}",
                "  .topic h4{margin:0 0 6px 0; font-size:14px; display:flex; justify-content:space-between; align-items:center}",
                "  .meta{font-size:12px; color:#9CA3AF; margin-bottom:8px}",
                "  .progress{background:#111827; border-radius:999px; height:12px; overflow:hidden}",
                "  .progress-bar{height:100%; border-radius:999px}",
                "</style></head><body>",
                "<div class='container'>"
            ]

            statuses = {}
            unlocked_assigned = False

            for t in data[subject].keys():
                df = st.session_state["progress"][subject].get(t)
                completed = int(df["Completed"].sum()) == len(df) if isinstance(df, pd.DataFrame) else False
                
                if completed:
                    statuses[t] = "completed"
                elif not unlocked_assigned:
                    statuses[t] = "unlocked"
                    unlocked_assigned = True
                else:
                    statuses[t] = "locked"

                if isinstance(df, pd.DataFrame):
                    completed_count = int(df["Completed"].sum())
                    total = len(df)
                else:
                    completed_count = 0
                    total = len(data[subject][t])
                percent = (completed_count / total) * 100 if total > 0 else 0

                # color mapping
                if percent >= 100:
                    color = "#16A34A"  # green
                elif percent > 0:
                    color = "#F59E0B"  # orange
                else:
                    color = "#EF4444"  # red

                html_parts.append(
                    f"<div class='topic'><h4><span style='font-weight:600'>{t}</span>"
                    f"<span style='font-size:13px;color:#E6EEF8'>{percent:.0f}%</span></h4>"
                )
                html_parts.append(f"<div class='meta'>{completed_count} of {total} subtopics completed</div>")
                html_parts.append(
                    "<div class='progress'>"
                    f"<div class='progress-bar' style='width:{percent}%; background:{color};'></div>"
                    "</div></div>"
                )

            html_parts.append("</div></body></html>")
            html_string = "".join(html_parts)

            # Render the HTML iframe (scrollable)
            components.html(html_string, height=560, scrolling=True)

    with col2:
        st.subheader("📈 Personalized Learning Roadmap 🛣️")
        st_lottie(lottie_bot, height=350, key="main1")

        if "roadmap_generated" not in st.session_state:
            st.session_state["roadmap_generated"] = False
        if "roadmap_data" not in st.session_state:
            st.session_state["roadmap_data"] = None

        if not st.session_state["roadmap_generated"]:
            if st.button("🚀 Generate Roadmap"):
                completed_subtopics = []
                if topic in st.session_state["progress"][subject]:
                    df = st.session_state["progress"][subject][topic]
                    completed_subtopics = df[df["Completed"]]["Subtopic"].tolist()

                payload = {
                    "subject": subject,
                    "topic": topic,
                    "time": "4 weeks",  # you could expose this in UI
                    "knowledge_level": "Beginner",  # expose this too if needed
                    "completed_subtopics": completed_subtopics,
                }

                try:
                    res = requests.post("http://localhost:5000/api/roadmap", json=payload)
                    if res.status_code == 200:
                        st.session_state["roadmap_data"] = res.json()
                        st.session_state["roadmap_generated"] = True
                        st.rerun()
                    else:
                        st.error("Error: " + res.text)
                except Exception as e:
                    st.error(f"Backend error: {e}")

    if st.session_state.get("roadmap_generated") and st.session_state.get("roadmap_data"):
        st.markdown("---")
        st.subheader("📌 Your Personalized Roadmap")

        roadmap_data = st.session_state["roadmap_data"]

        # storage for quizzes
        if "quiz_data" not in st.session_state:
            st.session_state["quiz_data"] = {}

        # custom CSS
        st.markdown("""
        <style>
        .stExpander {
            background-color: #0F172A !important;
            border: 1px solid #1E3A8A !important;
            border-radius: 12px !important;
            margin-bottom: 12px !important;
        }
        .stExpander summary {
            font-size: 18px !important;
            font-weight: 600 !important;
            color: #60A5FA !important;
        }
        .subtopic-card {
            background: #1E293B;
            padding: 12px;
            margin: 8px 0;
            border-radius: 8px;
        }
        .subtopic-title {
            font-weight: 600;
            color: #F9FAFB;
        }
        .subtopic-desc {
            font-size: 14px;
            color: #CBD5E1;
            margin-top: 6px;
        }
        </style>
        """, unsafe_allow_html=True)

        # render roadmap
        for week, details in roadmap_data.items():
            with st.expander(f"{week}: {details['topic']}"):
                for i, sub in enumerate(details["subtopics"], start=1):
                    key = f"{week}_{i}"
                    st.markdown(
                        f"""
                        <div class="subtopic-card">
                            <div class="subtopic-title">📌 {i}. {sub['subtopic']} ({sub['time']})</div>
                            <div class="subtopic-desc">{sub['description']}</div>
                        </div>
                        """,
                        unsafe_allow_html=True
                    )

                    # quiz button
                    if st.button(f"Start Quiz - {sub['subtopic']}", key=f"quiz_btn_{key}"):
                        payload = {
                            "course": subject,
                            "topic": details["topic"],
                            "subtopic": sub["subtopic"],
                            "description": sub["description"],
                        }
                        try:
                            res = requests.post("http://localhost:5000/api/quiz", json=payload)
                            if res.status_code == 200:
                                quiz_data = res.json()
                                st.session_state["quiz_data"][key] = quiz_data
                                st.rerun()
                            else:
                                st.error("Quiz error: " + res.text)
                        except Exception as e:
                            st.error(f"Backend error: {e}")

                    # render quiz if already loaded
                    if key in st.session_state["quiz_data"]:
                        st.markdown("#### 📝 Quiz Questions")
                        quiz_questions = st.session_state["quiz_data"][key].get("questions", [])

                        for qn, q in enumerate(quiz_questions, start=1):
                            # show question
                            st.markdown(f"**Q{qn}. {q.get('question','(no question)')}**")

                            # Unique key for this radio: include week, subtopic index and question number
                            radio_key = f"{key}_sub{i}_q{qn}_sel"

                            # radio - returns the selected option (string)
                            selected_option = st.radio(
                                label=f"Choose an option for Q{qn}",
                                options=q.get("options", []),
                                key=radio_key,
                            )

                            # Safely parse correct index
                            try:
                                correct_idx = int(q.get("answerIndex", 0))
                            except Exception:
                                # fallback if non-int / malformed
                                try:
                                    correct_idx = int(str(q.get("answerIndex", "0")).strip())
                                except Exception:
                                    correct_idx = 0

                            # Find selected index (None if not found)
                            try:
                                selected_idx = q.get("options", []).index(selected_option)
                            except ValueError:
                                selected_idx = None

                            # If user has a selection, show clear feedback
                            if selected_idx is not None:
                                # correct
                                if selected_idx == correct_idx:
                                    st.markdown(
                                        f"""
                                        <div style="background:#052e16; color:#bbf7d0; padding:10px; border-radius:8px; margin-top:6px">
                                            ✅ <b>Correct!</b> You selected: <code>{selected_option}</code>
                                        </div>
                                        """,
                                        unsafe_allow_html=True,
                                    )
                                else:
                                    # incorrect -> show both user's answer and the correct answer
                                    correct_answer = q.get("options", [])[correct_idx] if 0 <= correct_idx < len(q.get("options", [])) else "(unknown)"
                                    st.markdown(
                                        f"""
                                        <div style="background:#3b0a0a; color:#fecaca; padding:10px; border-radius:8px; margin-top:6px">
                                            ❌ <b>Incorrect.</b> You selected: <code>{selected_option}</code><br>
                                            ✅ <b>Correct answer:</b> <code>{correct_answer}</code>
                                        </div>
                                        """,
                                        unsafe_allow_html=True,
                                    )

                                # show explanation / reasoning in a neutral card below
                                explanation = q.get("reason", "No explanation provided.")
                                st.markdown(
                                    f"""
                                    <div style="background:#0b1220; color:#cbd5e1; padding:10px; border-radius:8px; margin-top:6px">
                                        <b>Explanation:</b> {explanation}
                                    </div>
                                    """,
                                    unsafe_allow_html=True,
                                )

