# -------------------------------------------------------------------------------------
#                           IMPORTING LIBRARIES
# -------------------------------------------------------------------------------------

import streamlit as st
import pandas as pd
import numpy as np
from datetime import datetime, timedelta
import json
from mariaDB_conn import get_Connection
import plotly.express as px

# -------------------------------------------------------------------------------------
#                           PAGE LAYOUT
# -------------------------------------------------------------------------------------

st.set_page_config(page_title="ClassGenie Reports", layout="wide")

# -------------------------------------------------------------------------------------
#                           USER SESSION LOADING AND DATA FETCHING
# -------------------------------------------------------------------------------------

SESSION_PATH = "D:\\MajorProject\\LMS\\VirtualTeacher - Python\\user_session.json"

# Load user session
with open(SESSION_PATH, "r") as f:
    user_data = json.load(f)
student_name = f"{user_data.get('fname', '')} {user_data.get('lname', '')}".strip()
student_userid = user_data.get('userID')

# -------------------------------------------------------------------------------------
#                           SIDEBAR FORMATTING
# -------------------------------------------------------------------------------------

st.sidebar.title("📊 Progress Report")
st.sidebar.markdown("**Track your journey, one test at a time! 📈**")

st.sidebar.markdown(
    "This page gives you a detailed view of your performance across subjects. "
    "You’ll see your scores, accuracy, and time trends, along with subject-specific insights. "
    "Each report shows your last few attempts, marks variation, and answer distribution so you know where you stand. \n\n"
    "We also predict your upcoming scores using smart analytics — helping you stay one step ahead in your preparation. "
    "Use this page to reflect on your progress, identify strengths and weaknesses, and set clear goals for improvement. 🚀"
)

# -------------------------------------------------------------------------------------
#                           SUMMARY CARDS - AVG. SCORE, BEST SCORE, ACCURACY, AVG. TIME
# -------------------------------------------------------------------------------------

def show_summary_kpis(df_all):
    if df_all.empty:
        return
    
    avg_score = df_all["score"].mean()
    best_score = df_all["score"].max()
    accuracy = (df_all["correct"].sum() / df_all["total_questions"].sum()) * 100
    avg_time = df_all["time_taken"].mean()

    with st.container():
        col1, col2, col3, col4 = st.columns(4)

        # Card 1 - Avg Score
        with col1:
            st.markdown(f"""
            <div style="
                padding:15px;
                border-radius:12px;
                background:linear-gradient(145deg, #1e1e1e, #2a2a2a);
                border: 1px solid #333;
                box-shadow: 2px 2px 10px rgba(0,0,0,0.6), -2px -2px 10px rgba(50,50,50,0.3);
                text-align:center;">
                <h4 style="color:#AAAAAA; font-weight:500; margin-bottom:8px;">📊 Avg. Score</h4>
                <h2 style="color:#4DB6AC; font-weight:700; margin:0;">{avg_score:.1f}</h2>
            </div>
            """, unsafe_allow_html=True)

        # Card 2 - Best Score
        with col2:
            st.markdown(f"""
            <div style="
                padding:15px;
                border-radius:12px;
                background:linear-gradient(145deg, #1e1e1e, #2a2a2a);
                border: 1px solid #333;
                box-shadow: 2px 2px 10px rgba(0,0,0,0.6), -2px -2px 10px rgba(50,50,50,0.3);
                text-align:center;">
                <h4 style="color:#AAAAAA; font-weight:500; margin-bottom:8px;">🏆 Best Score</h4>
                <h2 style="color:#42A5F5; font-weight:700; margin:0;">{best_score}</h2>
            </div>
            """, unsafe_allow_html=True)

        # Card 3 - Accuracy
        with col3:
            st.markdown(f"""
            <div style="
                padding:15px;
                border-radius:12px;
                background:linear-gradient(145deg, #1e1e1e, #2a2a2a);
                border: 1px solid #333;
                box-shadow: 2px 2px 10px rgba(0,0,0,0.6), -2px -2px 10px rgba(50,50,50,0.3);
                text-align:center;">
                <h4 style="color:#AAAAAA; font-weight:500; margin-bottom:8px;">🎯 Accuracy</h4>
                <h2 style="color:#81C784; font-weight:700; margin:0;">{accuracy:.1f}%</h2>
            </div>
            """, unsafe_allow_html=True)

        # Card 4 - Avg Time
        with col4:
            st.markdown(f"""
            <div style="
                padding:15px;
                border-radius:12px;
                background:linear-gradient(145deg, #1e1e1e, #2a2a2a);
                border: 1px solid #333;
                box-shadow: 2px 2px 10px rgba(0,0,0,0.6), -2px -2px 10px rgba(50,50,50,0.3);
                text-align:center;">
                <h4 style="color:#AAAAAA; font-weight:500; margin-bottom:8px;">⏱️ Avg. Time</h4>
                <h2 style="color:#FFB74D; font-weight:700; margin:0;">{avg_time/60:.1f} min</h2>
            </div>
            """, unsafe_allow_html=True)


# -------------------------------------------------------------------------------------
#                           FETCHING TEST RESULTS FROM DATABASE
# -------------------------------------------------------------------------------------

def fetch_student_results(student_id, subject=None, limit = 5):
    conn = get_Connection()
    cursor = conn.cursor(dictionary=True)  # dict rows -> nice for DataFrame
    
    query = """
    SELECT exam, subject, score, correct, wrong, not_attempted, total_questions,
           total_questions*4 AS total_marks,
           time_taken, DATE(start_time) AS date_taken
    FROM test_results
    WHERE user_id = %s AND subject = %s
    ORDER BY start_time DESC
    LIMIT %s
    """
    cursor.execute(query, (student_id, subject, limit))
    
    rows = cursor.fetchall()
    conn.close()
    return pd.DataFrame(rows) if rows else pd.DataFrame()

# -------------------------------------------------------------------------------------
#                           FORMAT TIME (SECONDS TO HH:MM:SS)
# -------------------------------------------------------------------------------------

def format_time(seconds):
    try:
        return str(timedelta(seconds=int(seconds)))
    except:
        return f"{seconds} sec"

# -------------------------------------------------------------------------------------
#                           INDIVIDUAL SUBJECT REPORT
# -------------------------------------------------------------------------------------

def subject_report(subject, df):
    st.subheader(f"📘 {subject} Report")
    
    if df.empty:
        st.warning(f"No records found for {subject}.")
        return

    # Format time_taken
    df["time_taken"] = df["time_taken"].apply(format_time)

    display_df = df[["score", "correct", "wrong", "not_attempted", "total_questions", "total_marks", "time_taken", "date_taken"]]
    display_df = display_df.rename(columns={
        "score": "Score",
        "correct": "Correct",
        "wrong": "Incorrect",
        "not_attempted": "Not Attempted",
        "total_questions": "Total Questions",
        "total_marks": "Total Marks",
        "time_taken": "Test Duration",
        "date_taken": "Date Taken"
    })

    st.write("### Last 5 Scores")
    st.table(display_df)
    
    # Score Trend
    st.write("### Marks Variation")
    fig = px.line(df, x="date_taken", y="score", markers=True, line_shape="spline", labels={"date_taken": "Date Taken", "score": "Score"})
    fig.update_traces(line_color="#1f77b4", line_width=2.5)
    st.plotly_chart(fig, use_container_width=True)

    
    # Accuracy Trend
    st.write("### Accuracy Trend")
    df["accuracy"] = (df["correct"] / df["total_questions"]) * 100
    fig = px.line(df, x="date_taken", y="accuracy", markers=True, line_shape="spline", labels={"date_taken": "Date Taken", "accuracy": "Accuracy %"})
    fig.update_traces(line_color="#1f77b4", line_width=2.5)
    st.plotly_chart(fig, use_container_width=True)

    # Correct/Wrong/NA Breakdown (Donut Chart)
    st.write("### Answer Distribution")
    totals = {
        "Correct": df["correct"].sum(),
        "Wrong": df["wrong"].sum(),
        "Not Attempted": df["not_attempted"].sum()
    }
    pie_df = pd.DataFrame(list(totals.items()), columns=["Category", "Count"])
    if pie_df["Count"].sum() > 0:
        fig = px.pie(pie_df, values="Count", names="Category", hole=0.4,
                    color_discrete_sequence=px.colors.qualitative.Set2)
        st.plotly_chart(fig, use_container_width=True)
    else:
        st.info("No answers recorded yet.")

    st.markdown("---")

# -------------------------------------------------------------------------------------
#                           GENERATING OVERALL REPORT
# -------------------------------------------------------------------------------------

def overall_report(df_all):
    st.header("📈 Overall Performance")

    if df_all.empty:
        st.warning("No records found.")
        return
    
    # Avg score per subject
    avg_by_subject = df_all.groupby("subject")["score"].mean().reset_index()
    st.write("### Average Score by Subject")
    fig1 = px.bar(avg_by_subject, x="subject", y="score", color="subject", text="score")
    st.plotly_chart(fig1, use_container_width=True)

    # Time vs Score scatter
    st.write("### Time vs Score")
    fig2 = px.scatter(df_all, x="time_taken", y="score", color="subject",
                      hover_data=["date_taken"], labels={"time_taken": "Time Taken (s)", "score": "Score"})
    st.plotly_chart(fig2, use_container_width=True)

# -------------------------------------------------------------------------------------
#                           PREDICTING AND DISPLAYING FINAL SCORE
# -------------------------------------------------------------------------------------

def combined_prediction(df_scores, alpha=0.6, weight_lr=0.4):
    """
    Combines Linear Regression and Exponential Smoothing for score prediction.
    df_scores: DataFrame with columns ['date_taken', 'score']
    alpha: smoothing factor for exponential smoothing
    weight_lr: weight for linear regression in final blend
    """
    if df_scores.empty or len(df_scores) < 2:
        return None

    scores = df_scores["score"].values
    x = np.arange(len(scores))

    # --- Linear Regression ---
    coeffs = np.polyfit(x, scores, 1)
    lr_next = np.polyval(coeffs, len(x))

    # --- Exponential Smoothing ---
    forecast = scores[0]
    for s in scores[1:]:
        forecast = alpha * s + (1 - alpha) * forecast
    es_next = forecast

    # --- Combine ---
    final_pred = weight_lr * lr_next + (1 - weight_lr) * es_next      
    return final_pred, lr_next, es_next

def score_prediction_section(df_all, exam_name="JEE/NEET"):
    st.header(f"📌 {exam_name} Final Score Prediction")

    if df_all.empty:
        st.warning("Not enough data for prediction.")
        return

    df_sorted = df_all.sort_values("date_taken")
    pred, lr_pred, es_pred = combined_prediction(df_sorted)

    if pred is None:
        st.info("Need at least 2 tests to predict future score.")
        return

    displayPredScore(pred, lr_pred, es_pred)
    
    # Visualization
    x = np.arange(len(df_sorted))
    coeffs = np.polyfit(x, df_sorted["score"].values, 1)
    trend = np.polyval(coeffs, x)

    import plotly.graph_objects as go
    fig = go.Figure()
    fig.add_trace(go.Scatter(x=df_sorted["date_taken"], y=df_sorted["score"], mode="lines+markers", name="Actual Score"))
    fig.add_trace(go.Scatter(x=df_sorted["date_taken"], y=trend, mode="lines", name="Trendline (LR)"))
    fig.add_trace(go.Scatter(x=[df_sorted["date_taken"].iloc[-1] + timedelta(days=7)], 
                             y=[pred], mode="markers+text", 
                             name="Predicted", text=[f"Pred: {int(pred)}"],
                             textposition="top center", marker=dict(color="red", size=10)))
    st.plotly_chart(fig, use_container_width=True)

def displayPredScore(pred, lr_pred, es_pred):

    with st.container():
        col1, col2, col3 = st.columns(3)

        # Card 1 - Next Score
        with col1:
            st.markdown(f"""
            <div style="
                padding:15px;
                border-radius:12px;
                background:linear-gradient(145deg, #1e1e1e, #2a2a2a);
                border: 1px solid #333;
                box-shadow: 2px 2px 10px rgba(0,0,0,0.6), -2px -2px 10px rgba(50,50,50,0.3);
                text-align:center;">
                <h4 style="color:#AAAAAA; font-weight:500; margin-bottom:8px;">🔮 Predicted Next Score</h4>
                <h2 style="color:#4DB6AC; font-weight:700; margin:0;">{int(pred)}</h2>
            </div>
            """, unsafe_allow_html=True)

        # Card 2 - Linear Regression Score 
        with col2:
            st.markdown(f"""
            <div style="
                padding:15px;
                border-radius:12px;
                background:linear-gradient(145deg, #1e1e1e, #2a2a2a);
                border: 1px solid #333;
                box-shadow: 2px 2px 10px rgba(0,0,0,0.6), -2px -2px 10px rgba(50,50,50,0.3);
                text-align:center;">
                <h4 style="color:#AAAAAA; font-weight:500; margin-bottom:8px;">📈 Linear Regression Score</h4>
                <h2 style="color:#42A5F5; font-weight:700; margin:0;">{int(lr_pred)}</h2>
            </div>
            """, unsafe_allow_html=True)

        # Card 3 - Exponential Smoothing Score
        with col3:
            st.markdown(f"""
            <div style="
                padding:15px;
                border-radius:12px;
                background:linear-gradient(145deg, #1e1e1e, #2a2a2a);
                border: 1px solid #333;
                box-shadow: 2px 2px 10px rgba(0,0,0,0.6), -2px -2px 10px rgba(50,50,50,0.3);
                text-align:center;">
                <h4 style="color:#AAAAAA; font-weight:500; margin-bottom:8px;">📊 Exponential Smooth Score</h4>
                <h2 style="color:#81C784; font-weight:700; margin:0;">{int(es_pred)}</h2>
            </div>
            """, unsafe_allow_html=True)

# -------------------------------------------------------------------------------------
#                           MAIN SECTION - CALLING ABOVE FUNCTIONS
# -------------------------------------------------------------------------------------

subjects = ["Physics", "Chemistry", "Mathematics", "Biology", "All subject"]
exam = fetch_student_results(student_userid, 'Physics', 1)['exam'][0] if not fetch_student_results(student_userid, 'Physics', 1).empty else 'N/A'

def get_exam():
    return exam

st.title("📊 Student Performance Report")

# Show student details
st.markdown(f"""
### 👤 Student: **{student_name}**  
### 🏆 Exam: **{exam}**
""")

df_all = pd.concat([fetch_student_results(student_userid, subj) for subj in subjects])
df = fetch_student_results(student_userid, "All subject")
show_summary_kpis(df)

tab1, tab2, tab3, tab4, tab5 = st.tabs(subjects)
# Apply custom CSS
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
for subj, tab in zip(subjects, [tab1, tab2, tab3, tab4, tab5]):
    with tab:
        df_sub = fetch_student_results(student_userid, subj)
        subject_report(subj, df_sub)

# Overall
overall_report(df_all)

# Score Predictor
score_prediction_section(df_all, exam)


