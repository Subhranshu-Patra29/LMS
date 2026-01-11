#---------------------------------------------------------------
                # IMPORTING LIBRARIES
#---------------------------------------------------------------

import sys
import os
import smtplib
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart

from essaygrader import gradeEssay
from essayRemarks import essay_remarks

import pytesseract
import cv2
from pdf2image import convert_from_path

#---------------------------------------------------------------
                # DECLARE CONSTANTS
#---------------------------------------------------------------

SENDER_MAIL = "surajsubh37@gmail.com"
SUBJECT = "Assessment Feedback"
APP_PASSWORD = "zcjp gmnw ckip lpyf"

#---------------------------------------------------------------
                # Extracting text from image
#---------------------------------------------------------------

def extract_text_from_image(image_path):
    img = cv2.imread(image_path)
    gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
    gray = cv2.threshold(gray, 150, 255, cv2.THRESH_BINARY)[1]
    text = pytesseract.image_to_string(gray, lang="eng")
    return text

def extract_text_from_pdf(pdf_path):
    pages = convert_from_path(pdf_path)
    full_text = ""
    for page in pages:
        text = pytesseract.image_to_string(page, lang="eng")
        full_text += text + "\n"
    return full_text

#---------------------------------------------------------------
                # GRADING SOLUTION AND 
                # GENERATING REMARKS 
                # TO SEND BY MAIL
#---------------------------------------------------------------

def grade_solution(file_path: str, student_mail: str) -> int:
    ext = os.path.splitext(file_path)[1].lower()
    path_prefix = "D:\\MajorProject\\LMS\\VirtualTeacher\\VirtualTeacher\\src\\main\\resources\\static"
    file_path = file_path.replace("\\", "/")
    file_path = path_prefix + file_path

    if not os.path.isfile(file_path):
        print("0")
        raise FileNotFoundError(f"File not found: {file_path}")

    if ext == ".txt":
        title, content = get_title_and_content(file_path)

    elif ext in [".jpg", ".png"]:
        content = extract_text_from_image(file_path)
        title = "Handwritten Essay"

    elif ext == ".pdf":
        content = extract_text_from_pdf(file_path)
        title = "Handwritten Essay"

    else:
        raise ValueError("Unsupported file type")

    remarks = essay_remarks(title, content)

    pred_score = gradeEssay(content)
    mapped_Score = pred_score * 4

    send_email(student_mail, remarks, mapped_Score)

    return mapped_Score

def get_title_and_content(file_path: str):
    with open(file_path, "r", encoding="utf-8") as f:
        lines = f.readlines()

    # Strip whitespace/newlines
    lines = [line.strip() for line in lines]

    # Find first non-empty line → Title
    title = None
    for i, line in enumerate(lines):
        if line:  # skip blank lines
            title = line
            content = "\n".join(l for l in lines[i+1:] if l)  # rest of text, skip empty lines
            break

    return title, content

def send_email(receiver_mail, remarks, mapped_Score):
    # Create the email
    msg = MIMEMultipart()
    msg["From"] = SENDER_MAIL
    msg["To"] = receiver_mail
    msg["Subject"] = SUBJECT
    
    # Attach plain text body
    body = f"Dear {receiver_mail},\n\nFeedback:\n\n{remarks}\n\nYour Score: {mapped_Score}/20"
    msg.attach(MIMEText(body, "plain"))

    try:
        # Connect to Gmail SMTP server
        with smtplib.SMTP("smtp.gmail.com", 587) as server:
            server.starttls()  # Secure the connection
            server.login(SENDER_MAIL, APP_PASSWORD)
            server.send_message(msg)
    except Exception as e:
        pass

if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("0")
        sys.exit(1)

    solution_url = sys.argv[1]
    student_email = sys.argv[2]
    grade = grade_solution(solution_url, student_email)
    print(grade)
