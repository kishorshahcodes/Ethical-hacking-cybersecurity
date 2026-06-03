
def check_password_strength(password):
    score = 0
    if len(password) >= 8:
        score += 1
    if any(c.isdigit() for c in password):
        score += 1
    if any(c.isalpha() for c in password):
        score += 1
    if any(not c.isalnum() for c in password):
        score += 1

    return {"score": score, "strong": score >= 3}
