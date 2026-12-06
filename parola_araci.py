"""
Password Toolkit

A small command-line security tool that does two things:
  1. check    : analyzes a password's strength and gives suggestions.
  2. generate : creates cryptographically secure random passwords.

Uses only the Python standard library (nothing to install).
"""

import argparse
import getpass
import math
import random
import string
import sys

# A small sample of very common weak passwords.
# In real life this list could hold millions of entries (e.g. rockyou.txt).
COMMON_PASSWORDS = {
    "123456", "12345678", "123456789", "password", "qwerty", "abc123",
    "111111", "123123", "admin", "letmein", "welcome", "iloveyou",
    "sifre", "sifre123", "parola", "parola123", "galatasaray", "fenerbahce",
    "besiktas", "trabzonspor", "qwerty123", "1q2w3e4r", "password1",
}

LOWER = string.ascii_lowercase
UPPER = string.ascii_uppercase
DIGITS = string.digits
SYMBOLS = "!@#$%^&*()-_=+[]{};:,.<>?"


def pool_size(password):
    """Returns the size of the character pool, based on the character types used."""
    size = 0
    if any(c in LOWER for c in password):
        size += len(LOWER)
    if any(c in UPPER for c in password):
        size += len(UPPER)
    if any(c in DIGITS for c in password):
        size += len(DIGITS)
    if any(not c.isalnum() for c in password):
        size += len(SYMBOLS)
    return size


def calculate_entropy(password):
    """
    Estimates the password's entropy in bits.
    Formula: length * log2(character pool size)
    The higher the entropy, the harder the password is to guess.
    """
    size = pool_size(password)
    if size == 0:
        return 0.0
    return len(password) * math.log2(size)


def has_sequence(password, length=3):
    """Looks for sequences of consecutive characters such as 'abc', '123', '321'."""
    count = 1
    direction = 0
    for previous, current in zip(password, password[1:]):
        diff = ord(current) - ord(previous)
        if diff in (1, -1) and direction in (0, diff):
            count += 1
            direction = diff
        else:
            count = 1
            direction = 0
        if count >= length:
            return True
    return False


def has_repeat(password, length=3):
    """Looks for the same character repeated in a row, such as 'aaa' or '111'."""
    count = 1
    for previous, current in zip(password, password[1:]):
        count = count + 1 if previous == current else 1
        if count >= length:
            return True
    return False


def analyze(password):
    """
    Analyzes a password and returns a dictionary with:
    score (0-100), level, entropy and a list of suggestions.
    """
    suggestions = []
    entropy = calculate_entropy(password)

    # Convert entropy to a 0-100 score (80 bits or more counts as "perfect")
    score = min(entropy / 80 * 100, 100)

    if len(password) < 8:
        suggestions.append("Use at least 8 characters (12 or more is ideal).")
        score = min(score, 20)
    elif len(password) < 12:
        suggestions.append("A password of 12 characters or more is much safer.")

    if password.lower() in COMMON_PASSWORDS:
        suggestions.append("This password is very common! Attackers try it first.")
        score = min(score, 5)

    if has_sequence(password):
        suggestions.append("Avoid sequences of characters (abc, 123).")
        score -= 15

    if has_repeat(password):
        suggestions.append("Do not repeat the same character in a row (aaa, 111).")
        score -= 15

    if not any(c in LOWER for c in password):
        suggestions.append("Add lowercase letters.")
    if not any(c in UPPER for c in password):
        suggestions.append("Add uppercase letters.")
    if not any(c in DIGITS for c in password):
        suggestions.append("Add digits.")
    if not any(not c.isalnum() for c in password):
        suggestions.append("Add special characters (like !, @, #).")

    score = max(0, min(100, round(score)))

    if score < 30:
        level = "Very weak"
    elif score < 50:
        level = "Weak"
    elif score < 70:
        level = "Medium"
    elif score < 90:
        level = "Strong"
    else:
        level = "Very strong"

    return {
        "score": score,
        "level": level,
        "entropy": round(entropy, 1),
        "suggestions": suggestions,
    }


def generate_password(length=16, upper=True, digits=True, symbols=True):
    """
    Generates a secure random password.
    random.SystemRandom is used instead of the normal 'random' functions
    because it draws on the operating system's secure randomness source,
    which makes the result unpredictable.
    """
    groups = [LOWER]
    if upper:
        groups.append(UPPER)
    if digits:
        groups.append(DIGITS)
    if symbols:
        groups.append(SYMBOLS)

    if length < len(groups):
        raise ValueError(f"Length must be at least {len(groups)}.")

    secure_random = random.SystemRandom()
    pool = "".join(groups)

    # Guarantee at least one character from every selected group
    password = [secure_random.choice(group) for group in groups]
    password += [secure_random.choice(pool) for _ in range(length - len(password))]
    secure_random.shuffle(password)
    return "".join(password)


def check_command(args):
    # getpass: the password is not shown while typing and is not saved in history
    password = args.password or getpass.getpass("Password to check: ")
    if not password:
        print("You entered an empty password.")
        return 1

    result = analyze(password)
    print(f"\nScore   : {result['score']}/100")
    print(f"Level   : {result['level']}")
    print(f"Entropy : {result['entropy']} bits")
    if result["suggestions"]:
        print("\nSuggestions:")
        for suggestion in result["suggestions"]:
            print(f"  - {suggestion}")
    else:
        print("\nGreat, nothing to suggest!")
    return 0


def generate_command(args):
    try:
        for _ in range(args.count):
            print(generate_password(args.length, not args.no_upper,
                                    not args.no_digits, not args.no_symbols))
    except ValueError as error:
        print(f"Error: {error}")
        return 1
    return 0


def main():
    parser = argparse.ArgumentParser(
        description="Password strength checker and generator")
    subparsers = parser.add_subparsers(dest="command", required=True)

    check = subparsers.add_parser("check", help="Analyze password strength")
    check.add_argument("--password",
                       help="(Not recommended) Type the password directly")
    check.set_defaults(handler=check_command)

    generate = subparsers.add_parser("generate",
                                     help="Generate random passwords")
    generate.add_argument("--length", type=int, default=16,
                          help="Password length (default: 16)")
    generate.add_argument("--count", type=int, default=1,
                          help="How many passwords to generate")
    generate.add_argument("--no-upper", action="store_true",
                          help="Do not use uppercase letters")
    generate.add_argument("--no-digits", action="store_true",
                          help="Do not use digits")
    generate.add_argument("--no-symbols", action="store_true",
                          help="Do not use symbols")
    generate.set_defaults(handler=generate_command)

    args = parser.parse_args()
    sys.exit(args.handler(args))


if __name__ == "__main__":
    main()
