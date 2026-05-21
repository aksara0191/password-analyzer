import re
import math

COMMON_PASSWORDS = [
    "password", "123456", "qwerty", "admin", "welcome"
]

def calculate_entropy(password):
    charset = 0

    if re.search(r"[a-z]", password):
        charset += 26
    if re.search(r"[A-Z]", password):
        charset += 26
    if re.search(r"[0-9]", password):
        charset += 10
    if re.search(r"[^A-Za-z0-9]", password):
        charset += 32

    entropy = len(password) * math.log2(charset) if charset else 0
    return round(entropy, 2)

def analyze_password(password):
    score = 0
    feedback = []

    # Length check
    if len(password) >= 12:
        score += 2
    elif len(password) >= 8:
        score += 1
    else:
        feedback.append("Password is too short.")

    # Complexity checks
    if re.search(r"[A-Z]", password):
        score += 1
    else:
        feedback.append("Add uppercase letters.")

    if re.search(r"[a-z]", password):
        score += 1
    else:
        feedback.append("Add lowercase letters.")

    if re.search(r"[0-9]", password):
        score += 1
    else:
        feedback.append("Add numbers.")

    if re.search(r"[^A-Za-z0-9]", password):
        score += 1
    else:
        feedback.append("Add special characters.")

    # Common password check
    if password.lower() in COMMON_PASSWORDS:
        feedback.append("Password is too common.")
        score = 0

    entropy = calculate_entropy(password)

    # Strength rating
    if score <= 2:
        strength = "Weak"
    elif score <= 5:
        strength = "Moderate"
    else:
        strength = "Strong"

    return {
        "strength": strength,
        "entropy": entropy,
        "feedback": feedback
    }

# Example usage
password = input("Enter password: ")

result = analyze_password(password)

print("\nPassword Strength:", result["strength"])
print("Entropy:", result["entropy"], "bits")

if result["feedback"]:
    print("\nSuggestions:")
    for item in result["feedback"]:
        print("-", item)
