import mysql.connector
import random

def get_db_connection():
    return mysql.connector.connect(
        host="localhost",
        user="root",
        password="dhanna",
        database="examgenie"
    )

def fetch_questions(exam, subject, count):
    conn = get_db_connection()
    cursor = conn.cursor(dictionary=True)

    if subject == "All Subjects":
        query = """
        SELECT question, option_a, option_b, option_c, option_d, correct_option
        FROM questions
        WHERE exam = %s
        ORDER BY RAND()
        LIMIT %s
        """
        cursor.execute(query, (exam, count))
    else:
        query = """
        SELECT question, option_a, option_b, option_c, option_d, correct_option
        FROM questions
        WHERE exam = %s AND subject = %s
        ORDER BY RAND()
        LIMIT %s
        """
        cursor.execute(query, (exam, subject, count))

    rows = cursor.fetchall()
    quiz_data = []

    for row in rows:
        options = {
            "A": row["option_a"],
            "B": row["option_b"],
            "C": row["option_c"],
            "D": row["option_d"]
        }
        option_items = list(options.items())
        random.shuffle(option_items)  # shuffle the order

        shuffled_options = [val for _, val in option_items]
        correct_text = options[row["correct_option"]]  # actual correct text

        quiz_data.append({
            "question": row["question"],
            "options": shuffled_options,
            "answer": correct_text
        })

    cursor.close()
    conn.close()
    return quiz_data
