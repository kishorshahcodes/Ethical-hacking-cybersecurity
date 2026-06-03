
def detect_phishing(email_text):
    keywords = ["urgent", "verify", "bank", "password", "login"]
    score = sum(1 for k in keywords if k in email_text.lower())
    return {"risk_score": score, "is_phishing": score >= 3}
