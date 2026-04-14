import re
import math

# -------------------------------
# COMMON PASSWORD CHECK
# -------------------------------
def is_common_password(password):
    try:
        with open("common_passwords.txt", "r", encoding="latin-1") as f:
            common = set(f.read().splitlines())
        return password in common
    except:
        return False


# -------------------------------
# ENTROPY CALCULATION
# -------------------------------
def calculate_entropy(password):
    pool = 0

    if re.search(r"[a-z]", password):
        pool += 26
    if re.search(r"[A-Z]", password):
        pool += 26
    if re.search(r"[0-9]", password):
        pool += 10
    if re.search(r"[!@#$%^&*(),.?\":{}|<>]", password):
        pool += 32

    if pool == 0:
        return 0

    entropy = len(password) * math.log2(pool)
    return round(entropy, 2)


# -------------------------------
# PATTERN DETECTION
# -------------------------------
def has_pattern(password):
    patterns = ["123", "abc", "qwerty", "password"]
    return any(p in password.lower() for p in patterns)


# -------------------------------
# MAIN STRENGTH CHECK
# -------------------------------
def check_password(password):
    score = 0
    feedback = []

    # Length
    if len(password) >= 12:
        score += 2
    elif len(password) >= 8:
        score += 1
    else:
        feedback.append("Password too short (min 8 characters).")

    # Character checks
    if re.search(r"[a-z]", password):
        score += 1
    else:
        feedback.append("Add lowercase letters.")

    if re.search(r"[A-Z]", password):
        score += 1
    else:
        feedback.append("Add uppercase letters.")

    if re.search(r"[0-9]", password):
        score += 1
    else:
        feedback.append("Add numbers.")

    if re.search(r"[!@#$%^&*(),.?\":{}|<>]", password):
        score += 1
    else:
        feedback.append("Add special characters.")

    # Common password penalty
    if is_common_password(password):
        feedback.append("This is a commonly used password.")
        score = 0

    # Pattern penalty
    if has_pattern(password):
        feedback.append("Avoid common patterns (123, abc, etc).")
        score -= 1

    entropy = calculate_entropy(password)

    return score, feedback, entropy


# -------------------------------
# STRENGTH LABEL
# -------------------------------
def get_strength(score, entropy):
    if entropy < 28:
        return "Very Weak"
    elif entropy < 36:
        return "Weak"
    elif entropy < 60:
        return "Medium"
    elif entropy < 80:
        return "Strong"
    else:
        return "Very Strong"


# -------------------------------
# MAIN PROGRAM
# -------------------------------
if __name__ == "__main__":
    password = input("Enter password: ")

    score, feedback, entropy = check_password(password)
    strength = get_strength(score, entropy)

    print(f"\nStrength: {strength}")
    print(f"Score: {score}/6")
    print(f"Entropy: {entropy} bits")

    if feedback:
        print("\nSuggestions:")
        for f in feedback:
            print(f"- {f}")
    else:
        print("Good password.")
