import streamlit as st
import scho_backend as backend
from streamlit_lottie import st_lottie
import requests
import pandas as pd

def load_lottieurl(url):
    r = requests.get(url)
    if r.status_code != 200:
        return None
    return r.json()

lottie_bot = load_lottieurl("https://lottie.host/668636f4-92fc-4f23-bc3b-4cc4a00e3604/fNTNcqHty9.json")

st.title("📂 Upload Your Files 📚")

st.write("Here you can upload notes or other documents you'd like to share with me to help you study.")
st.write("Once uploaded, I’ll better understand your course material and be able to provide higher quality answers 🤖")
st.write("Uploaded files will be stored on this server and will be accessible only to you. Of course, you can delete them anytime.")

st.sidebar.title('📂 File Upload Page')
st.sidebar.markdown("**Build and Enhance EduBot's Knowledge Base**")

st.sidebar.markdown(
    "The File Upload Page is where users can add documents to EduBot’s knowledge base 📚. Supported files (such as PDFs, Word docs, or text files) can be uploaded, managed, or removed anytime. EduBot processes these files using RAG (Retrieval-Augmented Generation) techniques, enabling it to answer questions with context from the uploaded material.\n\n"
    "This feature empowers students and teachers to customize EduBot’s knowledge, making it a powerful tool for study and teaching."
)

# Initialize session storage for uploaded files
if "uploaded_files_info" not in st.session_state:
    st.session_state.uploaded_files_info = backend.load_uploaded_files()

with st.container():
        st.write("---")
        left_column, right_column = st.columns(2)

        # File upload and processing
        with left_column:
            st.header("Build Your-Shelf! :books:")
            uploaded_files = st.file_uploader("Upload your file(s)", type=["txt", "pdf", "docx", "pptx"], accept_multiple_files=True)
            
            if uploaded_files and st.button("Process Upload"):
                result_msg = backend.process_files(uploaded_files)
                st.success(result_msg)
                st.session_state.uploaded = True

                # Save metadata
                new_files_info = []
                for f in uploaded_files:
                    file_info = {
                        "File Name": f.name,
                        "Size (KB)": round(len(f.getvalue()) / 1024, 2),
                        "Type": f.name.split(".")[-1].upper()
                    }
                    st.session_state.uploaded_files_info.append(file_info)
                    new_files_info.append(file_info)

                # Persist to disk
                backend.save_uploaded_files(st.session_state.uploaded_files_info)

        with right_column:
            st_lottie(lottie_bot, height=300, key="bot")
        
        # Show uploaded files table
        if st.session_state.uploaded_files_info:
            st.write("### 📑 Uploaded Files")
            df = pd.DataFrame(st.session_state.uploaded_files_info)
            st.table(df)
