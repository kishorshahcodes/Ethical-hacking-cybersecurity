
import json
import hashlib
from utils.security_logger import log_event

USER_DB = "data/users.json"
failed_attempts = {}
MAX_ATTEMPTS = 3

def load_users():
    with open(USER_DB, "r") as f:
        return json.load(f)

def hash_password(p):
    return hashlib.sha256(p.encode()).hexdigest()

def authenticate(username, password):
    users = load_users()

    if username not in users:
        log_event("INVALID USER: " + username)
        return False

    if failed_attempts.get(username, 0) >= MAX_ATTEMPTS:
        log_event("LOCKED USER: " + username)
        return False

    if users[username]["password"] == hash_password(password):
        log_event("SUCCESS LOGIN: " + username)
        failed_attempts[username] = 0
        return True
    else:
        failed_attempts[username] = failed_attempts.get(username, 0) + 1
        log_event("FAILED LOGIN: " + username)
        return False
