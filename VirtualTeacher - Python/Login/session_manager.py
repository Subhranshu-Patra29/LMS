import json
import os

SESSION_FILE = "user_session.json"

def load_session():
    if os.path.exists(SESSION_FILE):
        try:
            with open(SESSION_FILE, 'r') as f:
                data = json.load(f)
                if isinstance(data, dict):
                    return data
        except (json.JSONDecodeError, ValueError):
            pass  # file exists but is empty or malformed
    return {"is_logged_in": False, "username": ""}

def save_session(user_id, username, fname, lname):
    with open(SESSION_FILE, 'w') as f:
        json.dump({"is_logged_in": True, "userID": user_id, "username": username, "fname": fname, "lname":lname}, f)

def clear_session():
    if os.path.exists(SESSION_FILE):
        os.remove(SESSION_FILE)
