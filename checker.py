import re

def check_password_strength(password):
    score = 0
    suggestions = []

    # Check password length
    if len(password) >= 12:
        score += 20
    else:
        suggestions.append("Password should be at least 12 characters long.")

    # Check uppercase letters
    if re.search(r"[A-Z]", password):
        score += 20
    else:
        suggestions.append("Add at least one uppercase letter.")

    # Check lowercase letters
    if re.search(r"[a-z]", password):
        score += 20
    else:
        suggestions.append("Add at least one lowercase letter.")

    # Check digits
    if re.search(r"\d", password):
        score += 20
    else:
        suggestions.append("Add at least one number.")

    # Check special characters
    if re.search(r"[!@#$%^&*(),.?\":{}|<>]", password):
        score += 20
    else:
        suggestions.append("Add at least one special character.")

    # Determine strength
    if score <= 40:
        strength = "Weak"
    elif score <= 60:
        strength = "Medium"
    elif score <= 80:
        strength = "Strong"
    else:
        strength = "Very Strong"

    return score, strength, suggestions