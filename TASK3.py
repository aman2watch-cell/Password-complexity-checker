import re

def check_password_strength(password):
    length_error = len(password) < 8
    uppercase_error = re.search(r"[A-Z]", password) is None
    lowercase_error = re.search(r"[a-z]", password) is None
    digit_error = re.search(r"\d", password) is None
    special_char_error = re.search(r"[!@#$%^&*(),.?\":{}|<>]", password) is None

    score = 5 - sum([length_error, uppercase_error, lowercase_error, digit_error, special_char_error])

    if score == 5:
        strength = "Very Strong"
    elif score >= 4:
        strength = "Strong"
    elif score >= 3:
        strength = "Moderate"
    elif score >= 2:
        strength = "Weak"
    else:
        strength = "Very Weak"

    print("\nPassword Analysis:")
    print(f"- Length >= 8: {'✅' if not length_error else '❌'}")
    print(f"- Contains uppercase: {'✅' if not uppercase_error else '❌'}")
    print(f"- Contains lowercase: {'✅' if not lowercase_error else '❌'}")
    print(f"- Contains digit: {'✅' if not digit_error else '❌'}")
    print(f"- Contains special char: {'✅' if not special_char_error else '❌'}")
    print(f"\n🔐 Password Strength: {strength}")

def main():
    print("=== Password Strength Checker ===")
    password = input("Enter a password to check: ").strip()
    check_password_strength(password)

if __name__ == "_main_":
    main()