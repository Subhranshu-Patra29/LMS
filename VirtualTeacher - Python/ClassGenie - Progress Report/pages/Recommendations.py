# -------------------------------------------------------------------------------------
#                           IMPORTING LIBRARIES
# -------------------------------------------------------------------------------------

import streamlit as st
import json
import random
import pandas as pd
import plotly.express as px
from StudentReport import get_exam

# -------------------------------------------------------------------------------------
#                           LOAD ALL TOPICS AND THEIR BOOK RECOMMENDATIONS 
# -------------------------------------------------------------------------------------

TOPICSPATH = "D:\\MajorProject\\LMS\\VirtualTeacher - Python\\ClassGenie - Progress Report\\topics.json"
RECOMMENDATIONPATH = "D:\\MajorProject\\LMS\\VirtualTeacher - Python\\ClassGenie - Progress Report\\recommendation.json"
with open(TOPICSPATH, "r") as f:
    topics = json.load(f)

with open(RECOMMENDATIONPATH, "r") as f:
    recommendations = json.load(f)

st.title("📚 Personalized Book Recommendations")

# -------------------------------------------------------------------------------------
#                           SIDEBAR FORMATTING
# -------------------------------------------------------------------------------------

st.sidebar.title("📚 Book Recommendations")
st.sidebar.markdown("**Personalized study guidance, just for you! 📘**")

st.sidebar.markdown(
    "Here you’ll find carefully selected book suggestions tailored to your weak areas. "
    "We highlight topics you should focus on — ranked from Weak to Weakest — and recommend trusted books to strengthen them. \n\n"
    "You can easily explore your study plan visually, and click on specific topics to dive into detailed book suggestions. "
    "Think of this as your personal mentor, guiding you to the right resources at the right time. 🌟"
)

# -------------------------------------------------------------------------------------
#                           FUNCTION TO ANALYSE MOCK TEST RESULTS 
#                           AND FIND OUT WEAK AREAS & TOPICS
# -------------------------------------------------------------------------------------

def generate_recommendations(subject):
    if subject not in topics or subject not in recommendations:
        return []
    
    chosen_topics = random.sample(topics[subject], 3)
    ranking = ["Weak", "Weaker", "Weakest"]
    colors = ["#FFD700", "#FFA500", "#FF4500"]  # Yellow, Orange, Red
    rec_output = []
    for i, topic in enumerate(chosen_topics):
        rec_output.append({
            "rank": ranking[i],
            "topic": topic,
            "color": colors[i],
            "books": recommendations[subject][topic]
        })
    return rec_output

# -------------------------------------------------------------------------------------
#                           SETUP UI TO DISPLAY RECOMMENDATION FOR EACH SUBJECT
# -------------------------------------------------------------------------------------

exam = get_exam()
if exam == "JEE":
    tabs = st.tabs(["🔬 Physics", "⚗️ Chemistry", "📐 Mathematics"])
else:
    tabs = st.tabs(["🔬 Physics", "⚗️ Chemistry", "🧬 Biology"])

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

def show_recommendations(tab_id, subject):
    
    renamed_subj = {"physics":"Physics", "chemistry":"Chemistry", "biology":"Biology", "mathematics":"Maths"}
    with tabs[tab_id]:
        st.subheader(f"Weak Areas in {renamed_subj[subject]}")
        recs = generate_recommendations(subject)

        # Prepare data for pie chart
        pie_data = pd.DataFrame({
            "Topic": [rec["topic"] for rec in recs],
            "Rank": [rec["rank"] for rec in recs],
            "Value": [3, 2, 1]
        })

        # Create pie chart (donut style)
        fig = px.pie(
            pie_data,
            names="Topic",
            values="Value",
            color="Rank",
            color_discrete_map={
                "Weak": "#FFD700",
                "Weaker": "#FFA500",
                "Weakest": "#FF4500"
            },
            hole=0.4
        )
        fig.update_layout(showlegend=False)
        fig.update_traces(textinfo="label")

        # Split into 2 columns
        col1, col2 = st.columns([3, 1])  # left wider, right narrower

        with col1:
            st.plotly_chart(fig, use_container_width=True)

        with col2:
            st.markdown("""
            <div style='padding:10px'>
                <br><br>
                <span style='color:#FF4500;'>🔴 Weakest</span><br>
                <span style='color:#FFA500;'>🟠 Weaker</span><br>
                <span style='color:#FFD700;'>🟡 Weak</span>
            </div>
            """, unsafe_allow_html=True)

        # Show books if user clicks (using selectbox workaround)
        selected_topic = st.selectbox(
            "📌 Select a topic to see recommended books:",
            [rec["topic"] for rec in recs]
        )

        if selected_topic:

            for book in recommendations[subject][selected_topic]:
                st.markdown(f"""
                <div style='display:flex; justify-content:center;'>
                <div style='background-color:#1e1e2f; padding:14px; margin:10px 0; 
                            border-radius:12px; box-shadow:0 2px 6px rgba(0,0,0,0.6); width:85%;>
                    <span style='font-size:18px; color:#E0E0E0;'>📘 <b>{book}</b></span>
                </div>
                </div>
                """, unsafe_allow_html=True)
        

show_recommendations(0,"physics")
show_recommendations(1,"chemistry")
if exam == "JEE":
    show_recommendations(2,"mathematics")
else:
    show_recommendations(2,"biology")