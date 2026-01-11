import streamlit as st
import streamlit as st
import scho_backend as backend

st.title("👤 Student Profile")

st.sidebar.title('👤 Profile Page')
st.sidebar.markdown("**Update Personal Information**")

st.sidebar.markdown(
    "The Profile Page allows students and teachers to create and manage their personal information. Users can save details like their name, exam they are preparing for, class they are currently studying in, and learning preferences.\n\n"
    "EduBot uses this information to personalize explanations, suggest relevant resources, and adapt responses for a tailored learning experience. By keeping the profile updated, users ensure EduBot understands their needs better and provides more accurate guidance."
)


# Load profile data
profile = backend.load_profile()

if not profile.get("is_logged_in"):
    st.error("⚠️ No student is logged in.")
else:
    st.subheader(f"Welcome, {profile['fname']} {profile['lname']}")
    # Username formatting
    st.markdown(
        f"""
        <div style='
            background-color:#422445;
            padding:10px 15px;
            border-radius:10px;
            display:inline-block;
            font-size:16px;
            color:#e8dbe8;
        '>
        <b>Username: {profile['username']}</b>
        </div>
        """,
        unsafe_allow_html=True
    )

    st.write("---")

     # Select exam
    exam = st.selectbox(
        "Select Exam",
        ["JEE", "NEET"],
        index=["JEE", "NEET"].index(profile.get("exam", "JEE"))
    )

    # Select class
    cls = st.selectbox(
        "Select Class",
        ["11", "12", "dropper"],
        index=["11", "12", "dropper"].index(profile.get("class", "11"))
    )

    if st.button("💾 Save Profile"):
        profile["exam"] = exam
        profile["class"] = cls
        backend.save_profile(profile)
        st.success("Profile updated successfully!")