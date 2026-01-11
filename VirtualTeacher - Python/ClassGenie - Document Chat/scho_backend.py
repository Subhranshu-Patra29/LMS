import os
import re
import tempfile
import json
from PyPDF2 import PdfReader
from docx import Document
from pptx import Presentation
import re
import random
import atexit
import subprocess
from sklearn.cluster import KMeans
from sklearn.metrics.pairwise import cosine_similarity
import numpy as np
import requests
import tiktoken
from concurrent.futures import ThreadPoolExecutor

#########################
# 1) CONFIG
#########################

CHUNK_STORE = []
CHUNKS_FILE = "scholarshelf_chunks.json" 
UPLOADED_FILES_META = "uploaded_files.json"

EMBED_MODEL = "nomic-embed-text"
OLLAMA_URL = "http://localhost:11434/api/embeddings"

#########################
# 2) LOAD/SAVE CHUNKS
#########################

def load_chunks_from_disk():
    """
    Load saved chunks from a JSON file for persistence across restarts.
    """
    global CHUNK_STORE
    if os.path.exists(CHUNKS_FILE):
        try:
            with open(CHUNKS_FILE, "r", encoding="utf-8") as f:
                CHUNK_STORE = json.load(f)
            # print(f"Loaded {len(CHUNK_STORE)} chunks from {CHUNKS_FILE}")
        except Exception as e:
            print(f"Error loading {CHUNKS_FILE}: {e}")

def save_chunks_to_disk():
    """
    Saves current CHUNK_STORE to a JSON file for persistence.
    """
    try:
        with open(CHUNKS_FILE, "w", encoding="utf-8") as f:
            json.dump(CHUNK_STORE, f, ensure_ascii=False)
    except Exception as e:
        print(f"Error saving chunks: {e}")

#########################
# 3) LOAD/SAVE UPLOADED FILES
#########################

def load_uploaded_files():
    """Load uploaded files metadata from disk."""
    if os.path.exists(UPLOADED_FILES_META):
        try:
            with open(UPLOADED_FILES_META, "r", encoding="utf-8") as f:
                return json.load(f)
        except Exception as e:
            print(f"Error loading uploaded files: {e}")
    return []

def save_uploaded_files(files_info):
    """Save uploaded files metadata to disk."""
    try:
        with open(UPLOADED_FILES_META, "w", encoding="utf-8") as f:
            json.dump(files_info, f, ensure_ascii=False, indent=2)
    except Exception as e:
        print(f"Error saving uploaded files: {e}")

#########################
# 4) LOAD/SAVE STUDENT PROFILE
#########################

PROFILE_FILE = "D:\\MajorProject\\LMS\\VirtualTeacher - Python\\user_session.json"

def load_profile():
    """Load student profile from disk."""
    if os.path.exists(PROFILE_FILE):
        try:
            with open(PROFILE_FILE, "r", encoding="utf-8") as f:
                return json.load(f)
        except Exception as e:
            print(f"Error loading profile: {e}")
    return {"is_logged_in": False}

def save_profile(profile_data):
    """Save student profile to disk."""
    try:
        with open(PROFILE_FILE, "w", encoding="utf-8") as f:
            json.dump(profile_data, f, ensure_ascii=False, indent=2)
    except Exception as e:
        print(f"Error saving profile: {e}")

#########################
# 4) CORE FUNCTIONS
#########################

# =====================================================
# CHUNKING
# =====================================================

def chunk_text(text, max_tokens=500, overlap=100):
    enc = tiktoken.get_encoding("cl100k_base")
    tokens = enc.encode(text)

    chunks = []
    start = 0
    while start < len(tokens):
        end = start + max_tokens
        chunk_tokens = tokens[start:end]
        chunks.append(enc.decode(chunk_tokens))
        start += max_tokens - overlap
    return chunks

# =====================================================
# FILE PROCESSING
# =====================================================

def process_files(uploaded_files):
    """
    Process multiple uploaded files. Extract text, create chunks, and store in CHUNK_STORE.
    """
    if not uploaded_files:
        return "No files uploaded."

    total_chunks = 0
    for uploaded_file in uploaded_files:
        doc_name = uploaded_file.name
        text = ""

        # If PDF
        if doc_name.lower().endswith(".pdf"):
            with tempfile.NamedTemporaryFile(delete=False, suffix=".pdf") as tmp:
                tmp.write(uploaded_file.getvalue())
                tmp_path = tmp.name

            try:
                reader = PdfReader(tmp_path)
                for page in reader.pages:
                    text += page.extract_text()
            except Exception:
                return f"Error processing PDF file: {doc_name}"
        elif doc_name.lower().endswith(".docx"):
            try:
                with tempfile.NamedTemporaryFile(delete=False, suffix=".docx") as tmp:
                    tmp.write(uploaded_file.getvalue())
                    tmp_path = tmp.name
                doc = Document(tmp_path)
                text = "\n".join([para.text for para in doc.paragraphs])
            except Exception:
                return f"Error processing DOCX file: {doc_name}"
        elif doc_name.lower().endswith(".pptx"):
            try:
                with tempfile.NamedTemporaryFile(delete=False, suffix=".pptx") as tmp:
                    tmp.write(uploaded_file.getvalue())
                    tmp_path = tmp.name
                prs = Presentation(tmp_path)
                text = ""

                for i, slide in enumerate(prs.slides):
                    slide_text = f"\n--- Slide {i+1} ---\n"
                    for shape in slide.shapes:
                        # Extract visible text
                        if hasattr(shape, "text") and shape.text.strip():
                            slide_text += shape.text + "\n"

                        # Extract image alt text (if present)
                        if shape.shape_type == 13:  # 13 = PICTURE
                            alt_text = getattr(shape, "alternative_text", "").strip()
                            if alt_text:
                                slide_text += f"[Image Alt Text: {alt_text}]\n"

                    # Extract speaker notes
                    notes_slide = slide.notes_slide
                    if notes_slide and notes_slide.notes_text_frame:
                        notes_text = notes_slide.notes_text_frame.text.strip()
                        if notes_text:
                            slide_text += f"[Speaker Notes: {notes_text}]\n"

                    text += slide_text

            except Exception as e:
                return f"Error processing PPTX file: {doc_name} — {e}"
        else:
            try:
                text = uploaded_file.getvalue().decode("utf-8", errors="ignore")
            except Exception:
                return f"Error processing text file: {doc_name}"

        # Create chunks
        chunks = chunk_text(text)
        if not chunks:
            continue

        embeddings = embed_texts(chunks)

        for c, e in zip(chunks, embeddings):
            CHUNK_STORE.append({
                "doc_name": uploaded_file.name,
                "chunk_text": c,
                "embedding": e,
                "source": "uploaded",
                "file_type": uploaded_file.name.split(".")[-1],
                "chunk_id": len(CHUNK_STORE)
            })

        total_chunks += len(chunks)

    save_chunks_to_disk()
    rebuild_raptor()
    return f"Successfully processed {len(uploaded_files)} files. Total chunks created: {total_chunks}"

def find_relevant_chunk(query):
    """
    Find the most relevant chunk for a query using keyword matching.
    """
    if not CHUNK_STORE:
        return None

    keywords = re.findall(r"\w+", query.lower())
    # best_count = -1
    # best_chunk = None

    # for item in CHUNK_STORE:
    #     chunk_lower = item["chunk_text"].lower()
    #     match_count = sum(1 for kw in keywords if kw in chunk_lower)
    #     if match_count > best_count:
    #         best_count = match_count
    #         best_chunk = item["chunk_text"]

    # return best_chunk
    best = max(
        CHUNK_STORE,
        key=lambda c: sum(k in c["chunk_text"].lower() for k in keywords)
    )
    return best["chunk_text"]

def generate_answer(context, user_query, profile=None, model_choice="gemma34"):
    if not context:
        return "No relevant chunk found."

    profile_context = ""
    if profile and profile.get("is_logged_in"):
        exam = profile.get("exam", "")
        cls = profile.get("class", "")
        fname = profile.get("fname", "")
        lname = profile.get("lname", "")
        profile_context = (
            f"Student Info:\n"
            f"Name: {fname} {lname}\n"
            f"Exam: {exam}\n"
            f"Class: {cls}\n\n"
            "Please adapt your explanation according to this student's exam level and class.\n"
        )

    prompt = (
        f"{profile_context}\n\n"
        f"Context:\n{context}\n\n"
        "You are a helpful and highly detailed educational assistant. "
        "Using ONLY the given context, answer the following question thoroughly.\n\n"
        f"Question: {user_query}\n\n"
        "Please give a comprehensive, multi-paragraph explanation with examples or reasoning if relevant. Avoid short answers."
    )

    print(prompt)

    model_map = {
        "llama": "llama3.2",
        "gemma34": "gemma3:4b",
        "gemma31": "gemma3:1b",
    }

    model = model_map.get(model_choice, "gemma3:4b")
    return call_ollama(model, prompt)
    
def answer_user_query(query, model_choice="gemma34", retrieval_mode="raptor"):
    """
    1) Find relevant chunk with naive search
    2) Pass chunk + query to 'deepseek-r1'
    """
    if not CHUNK_STORE:
        return "No documents uploaded yet. Please upload a file first."

    if retrieval_mode == "keyword":
        chunk = find_relevant_chunk(query)
        if not chunk:
            return "No relevant data found in your documents."

        profile = load_profile()
        print(profile)
        return generate_answer(chunk, query, profile, model_choice)
    
    elif retrieval_mode == "raptor":
        chunk = raptor_retrieve(query)
        profile = load_profile()
        return generate_answer(chunk, query, profile, model_choice)
    
    else:
        return "❌ Unknown retrieval mode."
    
def generate_quiz_from_chunks(num_questions=5, model_choice="gemma34"):
    if not CHUNK_STORE:
        return []

    quiz = []

    model_map = {
        "llama": "llama3.2",
        "gemma34": "gemma3:4b",
        "gemma31": "gemma3:1b",
    }

    model = model_map.get(model_choice, "gemma3:4b")

    for i, item in enumerate(CHUNK_STORE[:num_questions]):
        context = item["chunk_text"]
        prompt = (
            f"Based on the following context:\n\n{context}\n\n"
            "Generate one multiple choice question with exactly 4 options (A, B, C, D), "
            "and also clearly specify the correct answer as 'Answer: <option>' at the end."
        )

        try:
            response = call_ollama(model=model,prompt=prompt)
            parsed = parse_question_from_response(response)
            if parsed:
                quiz.append(parsed)
        except Exception as e:
            print(f"Error during quiz generation: {e}")
            continue

    return quiz

def parse_question_from_response(response_text):
    """
    Extracts question, options, and correct answer from Gemini output.
    Expected format in response:
    Question: ...
    A) ...
    B) ...
    C) ...
    D) ...
    Answer: B
    """
    try:
        lines = response_text.strip().splitlines()
        question_line = next((line for line in lines if "?" in line), "")
        options = {}
        for opt in ["A", "B", "C", "D"]:
            match = next((line for line in lines if re.match(f"{opt}[).]", line.strip())), None)
            if match:
                options[opt] = match.split(")", 1)[-1].strip() if ")" in match else match.split(".", 1)[-1].strip()

        # Correct answer
        answer_line = next((line for line in lines if "answer:" in line.lower()), "")
        answer_match = re.search(r"[A-D]", answer_line.upper())
        answer = answer_match.group(0) if answer_match else None

        if question_line and len(options) == 4 and answer:
            # Shuffle Options
            options_list = list(options.items())
            random.shuffle(options_list)

            # Rebuild options and update correct answer
            shuffled_options = []
            correct_option = None
            for label, text in options_list:
                new_label = chr(65 + len(shuffled_options))  # A, B, C, D
                option_str = f"{new_label}) {text}"
                shuffled_options.append(option_str)
                if label == answer:
                    correct_option = option_str
            return {
                "question": question_line,
                "options": shuffled_options,
                "answer": correct_option
            }
    except Exception as e:
        print(f"Failed to parse response: {e}")
    
    return None

def cleanup_on_exit():
    """
    Deletes scholarshelf_chunks.json when the app exits.
    """
    if os.path.exists(CHUNKS_FILE):
        try:
            os.remove(CHUNKS_FILE)
            print(f"Deleted chunk file: {CHUNKS_FILE}")
        except Exception as e:
            print(f"Failed to delete chunk file: {e}")

atexit.register(cleanup_on_exit)

#########################
# 5) OLLAMA Functions
#########################

def call_ollama(model: str, prompt: str) -> str:
    """
    Calls an Ollama model (gemma, llama3.2, etc.) using subprocess.
    """
    try:
        result = subprocess.run(
            ["ollama", "run", model],
            input=prompt.encode("utf-8"),
            capture_output=True,
            check=True
        )
        return result.stdout.decode("utf-8").strip()
    except Exception as e:
        return f"Ollama error with {model}: {e}"
    
#########################
# 6) RAPTOR Functions
#########################

# =====================================================
# EMBEDDINGS (OLLAMA)
# =====================================================

def embed_texts(texts, max_workers=4):
    if isinstance(texts, str):
        texts = [texts]

    def embed_one(t):
        r = requests.post(
            OLLAMA_URL,
            json={"model": EMBED_MODEL, "prompt": t},
            timeout=120
        )
        vec = np.array(r.json()["embedding"], dtype=np.float32)
        return (vec / np.linalg.norm(vec)).tolist()

    with ThreadPoolExecutor(max_workers=max_workers) as ex:
        return list(ex.map(embed_one, texts))
    
def build_raptor_index(chunks, num_clusters=5):
    embeddings = [c["embedding"] for c in chunks]
    if not embeddings:
        return {}
    
    n_clusters = min(num_clusters, len(embeddings))
    if n_clusters < 1:
        n_clusters = 1
    
    kmeans = KMeans(n_clusters=n_clusters)
    labels = kmeans.fit_predict(embeddings)
    
    index = {}
    for label, chunk in zip(labels, chunks):
        index.setdefault(label, []).append(chunk)
    return index

def raptor_retrieve(query, top_k=3):
    if not RAPTOR_INDEX:
        return "No indexed chunks available. Please upload documents first."
    
    # Embed query
    q_embedding = embed_texts(query)[0]

    # Compare with cluster centroids
    best_chunks = []
    for cluster, items in RAPTOR_INDEX.items():
        cluster_embeds = [c["embedding"] for c in items]
        sims = cosine_similarity([q_embedding], cluster_embeds)[0]
        
        # Pick top chunks from each cluster
        top_indices = sims.argsort()[-top_k:][::-1]
        for idx in top_indices:
            best_chunks.append(items[idx])

    # Return best chunk texts
    return "\n".join(c["chunk_text"] for c in best_chunks[:top_k])
  
def rebuild_raptor():
    global RAPTOR_INDEX
    RAPTOR_INDEX = build_raptor_index(CHUNK_STORE)
