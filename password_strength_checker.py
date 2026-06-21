import string


def check_length(password):
    """Check password length."""
    return len(password) >= 8


def has_uppercase(password):
    """Check for uppercase letters."""
    return any(char.isupper() for char in password)


def has_lowercase(password):
    """Check for lowercase letters."""
    return any(char.islower() for char in password)


def has_digit(password):
    """Check for digits."""
    return any(char.isdigit() for char in password)


def has_special_character(password):
    """Check for special characters."""
    return any(char in string.punctuation for char in password)


def calculate_strength(password):
    """
    Calculate password strength score and feedback.
    Maximum score: 5
    """

    score = 0
    feedback = []

    if check_length(password):
        score += 1
    else:
        feedback.append("Password should be at least 8 characters long.")

    if has_uppercase(password):
        score += 1
    else:
        feedback.append("Add at least one uppercase letter.")

    if has_lowercase(password):
        score += 1
    else:
        feedback.append("Add at least one lowercase letter.")

    if has_digit(password):
        score += 1
    else:
        feedback.append("Add at least one number.")

    if has_special_character(password):
        score += 1
    else:
        feedback.append("Add at least one special character.")

    if score <= 2:
        strength = "Weak"
    elif score <= 4:
        strength = "Medium"
    else:
        strength = "Strong"

    return score, strength, feedback


def main():
    print("=" * 40)
    print("      PASSWORD STRENGTH ANALYZER")
    print("=" * 40)

    password = input("\nEnter a password: ")

    score, strength, feedback = calculate_strength(password)

    print("\nResults")
    print("-" * 40)
    print(f"Strength Score : {score}/5")
    print(f"Strength Level : {strength}")

    if feedback:
        print("\nSuggestions:")
        for item in feedback:
            print(f"• {item}")
    else:
        print("\nExcellent! Your password meets all criteria.")


if __name__ == "__main__":
    main()