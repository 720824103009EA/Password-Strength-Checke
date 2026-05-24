"""
Password Strength Checker
=========================
A beginner-friendly cybersecurity tool that evaluates the strength of a
user-supplied password using regular expressions and simple heuristics.

Author : Cybersecurity Internship Project
Module : Standard library only (re, string, math, getpass, os)
"""

import re
import string
import math
import os
import random
from getpass import getpass

# ---------------------------------------------------------------------------
# ANSI color codes for a colorful terminal experience
# ---------------------------------------------------------------------------
class Color:
    RESET = "\033[0m"
    RED = "\033[91m"
    YELLOW = "\033[93m"
    GREEN = "\033[92m"
    CYAN = "\033[96m"
    MAGENTA = "\033[95m"
    BOLD = "\033[1m"


# ---------------------------------------------------------------------------
# Common / leaked passwords (small built-in list, expandable)
# ---------------------------------------------------------------------------
COMMON_PASSWORDS = {
    "123456", "123456789", "12345678", "12345", "1234567",
    "password", "password1", "qwerty", "qwerty123", "abc123",
    "admin", "administrator", "welcome", "welcome1",
    "letmein", "iloveyou", "monkey", "dragon", "football",
    "111111", "000000", "987654321", "sunshine", "princess",
    "passw0rd", "trustno1", "master", "shadow", "ashley",
}


# ---------------------------------------------------------------------------
# Core analysis functions
# ---------------------------------------------------------------------------
def check_length(password: str) -> bool:
    """Return True if password meets minimum length (>=8)."""
    return len(password) >= 8


def has_uppercase(password: str) -> bool:
    return bool(re.search(r"[A-Z]", password))


def has_lowercase(password: str) -> bool:
    return bool(re.search(r"[a-z]", password))


def has_number(password: str) -> bool:
    return bool(re.search(r"\d", password))


def has_special(password: str) -> bool:
    # Any character that is NOT a letter or digit is considered special
    return bool(re.search(r"[^A-Za-z0-9]", password))


def is_common(password: str) -> bool:
    return password.lower() in COMMON_PASSWORDS


def calculate_entropy(password: str) -> float:
    """
    Calculate Shannon-style entropy in bits:
        entropy = length * log2(pool_size)
    """
    pool = 0
    if has_lowercase(password):
        pool += 26
    if has_uppercase(password):
        pool += 26
    if has_number(password):
        pool += 10
    if has_special(password):
        pool += len(string.punctuation)
    if pool == 0:
        return 0.0
    return round(len(password) * math.log2(pool), 2)


def score_password(password: str) -> int:
    """
    Score the password based on rules in the project brief.
    Maximum possible score: 9 (or 10 with the length-12 bonus).
    """
    score = 0
    if check_length(password):
        score += 2
    if has_uppercase(password):
        score += 1
    if has_lowercase(password):
        score += 1
    if has_number(password):
        score += 1
    if has_special(password):
        score += 2
    if len(password) >= 12:
        score += 2
    return score


def classify_strength(score: int, common: bool) -> str:
    """Convert a numeric score into a human-readable strength label."""
    if common:
        return "Very Weak"
    if score <= 2:
        return "Very Weak"
    if score <= 4:
        return "Weak"
    if score <= 6:
        return "Moderate"
    if score <= 8:
        return "Strong"
    return "Very Strong"


def get_suggestions(password: str) -> list:
    """Return a list of human-readable improvement tips."""
    tips = []
    if not check_length(password):
        tips.append("Increase password length to at least 8 characters.")
    if len(password) < 12:
        tips.append("Use 12 or more characters for stronger security.")
    if not has_uppercase(password):
        tips.append("Add uppercase letters (A-Z).")
    if not has_lowercase(password):
        tips.append("Add lowercase letters (a-z).")
    if not has_number(password):
        tips.append("Include numbers (0-9).")
    if not has_special(password):
        tips.append("Add special characters (e.g. !, @, #, $, %).")
    if is_common(password):
        tips.append("Avoid common or leaked passwords.")
    if not tips:
        tips.append("Excellent! Your password follows all best practices.")
    return tips


# ---------------------------------------------------------------------------
# Bonus: password generator suggestion
# ---------------------------------------------------------------------------
def suggest_password(length: int = 14) -> str:
    """Generate a strong random password using the standard library."""
    alphabet = string.ascii_letters + string.digits + "!@#$%^&*()-_=+"
    # Ensure at least one of each required class
    pw = [
        random.choice(string.ascii_uppercase),
        random.choice(string.ascii_lowercase),
        random.choice(string.digits),
        random.choice("!@#$%^&*()-_=+"),
    ]
    pw += [random.choice(alphabet) for _ in range(length - 4)]
    random.shuffle(pw)
    return "".join(pw)


# ---------------------------------------------------------------------------
# Reporting
# ---------------------------------------------------------------------------
def color_for_strength(label: str) -> str:
    return {
        "Very Weak": Color.RED,
        "Weak": Color.RED,
        "Moderate": Color.YELLOW,
        "Strong": Color.GREEN,
        "Very Strong": Color.GREEN,
    }.get(label, Color.RESET)


def build_report(password: str) -> dict:
    """Run all checks and return a structured report dict."""
    common = is_common(password)
    score = score_password(password)
    label = classify_strength(score, common)
    return {
        "password": password,
        "length": len(password),
        "uppercase": has_uppercase(password),
        "lowercase": has_lowercase(password),
        "number": has_number(password),
        "special": has_special(password),
        "common": common,
        "entropy": calculate_entropy(password),
        "score": score,
        "strength": label,
        "suggestions": get_suggestions(password),
    }


def print_report(report: dict) -> None:
    """Pretty-print the analysis report to the terminal."""
    c = color_for_strength(report["strength"])
    print()
    print(f"{Color.CYAN}{'-' * 50}{Color.RESET}")
    print(f"{Color.BOLD}Password Entered :{Color.RESET} {'*' * report['length']}")
    print(f"{Color.BOLD}Length           :{Color.RESET} {report['length']}")
    print(f"{Color.BOLD}Uppercase        :{Color.RESET} {report['uppercase']}")
    print(f"{Color.BOLD}Lowercase        :{Color.RESET} {report['lowercase']}")
    print(f"{Color.BOLD}Numbers          :{Color.RESET} {report['number']}")
    print(f"{Color.BOLD}Special Chars    :{Color.RESET} {report['special']}")
    print(f"{Color.BOLD}Common Password  :{Color.RESET} {report['common']}")
    print(f"{Color.BOLD}Entropy (bits)   :{Color.RESET} {report['entropy']}")
    print(f"{Color.BOLD}Score            :{Color.RESET} {report['score']}/10")
    print(f"{Color.BOLD}Strength         :{Color.RESET} {c}{report['strength']}{Color.RESET}")
    print(f"\n{Color.MAGENTA}Suggestions:{Color.RESET}")
    for tip in report["suggestions"]:
        print(f"  - {tip}")
    print(f"{Color.CYAN}{'-' * 50}{Color.RESET}\n")


def save_report(report: dict, filename: str = "password_report.txt") -> None:
    """Save a plain-text version of the report next to the script."""
    with open(filename, "a", encoding="utf-8") as f:
        f.write("=" * 50 + "\n")
        f.write(f"Length        : {report['length']}\n")
        f.write(f"Uppercase     : {report['uppercase']}\n")
        f.write(f"Lowercase     : {report['lowercase']}\n")
        f.write(f"Numbers       : {report['number']}\n")
        f.write(f"Special Chars : {report['special']}\n")
        f.write(f"Common        : {report['common']}\n")
        f.write(f"Entropy       : {report['entropy']} bits\n")
        f.write(f"Score         : {report['score']}/10\n")
        f.write(f"Strength      : {report['strength']}\n")
        f.write("Suggestions:\n")
        for tip in report["suggestions"]:
            f.write(f"  - {tip}\n")
        f.write("\n")
    print(f"{Color.GREEN}Report appended to {filename}{Color.RESET}")


# ---------------------------------------------------------------------------
# Interactive menu
# ---------------------------------------------------------------------------
def print_banner() -> None:
    print(f"{Color.CYAN}{Color.BOLD}")
    print("=" * 50)
    print("       PASSWORD STRENGTH CHECKER")
    print("       Cybersecurity Internship Project")
    print("=" * 50)
    print(Color.RESET)


def menu() -> None:
    print_banner()
    while True:
        print(f"{Color.BOLD}Menu:{Color.RESET}")
        print("  1. Check a password")
        print("  2. Generate a strong password")
        print("  3. Exit")
        choice = input("Choose an option (1-3): ").strip()

        if choice == "1":
            try:
                # getpass hides input; fall back if unavailable
                pwd = getpass("Enter your password: ")
            except Exception:
                pwd = input("Enter your password: ")

            if not pwd:
                print(f"{Color.RED}Invalid input: password cannot be empty.{Color.RESET}\n")
                continue
            if " " in pwd:
                print(f"{Color.YELLOW}Note: password contains spaces.{Color.RESET}")

            report = build_report(pwd)
            print_report(report)

            save = input("Save report to file? (y/n): ").strip().lower()
            if save == "y":
                save_report(report)

        elif choice == "2":
            suggestion = suggest_password()
            print(f"\n{Color.GREEN}Suggested strong password:{Color.RESET} {suggestion}\n")

        elif choice == "3":
            print(f"{Color.CYAN}Goodbye! Stay secure.{Color.RESET}")
            break
        else:
            print(f"{Color.RED}Invalid choice. Please pick 1, 2 or 3.{Color.RESET}\n")


# ---------------------------------------------------------------------------
# Entry point
# ---------------------------------------------------------------------------
if __name__ == "__main__":
    # Enable ANSI colors on Windows terminals
    if os.name == "nt":
        os.system("")
    try:
        menu()
    except KeyboardInterrupt:
        print(f"\n{Color.CYAN}Interrupted. Goodbye!{Color.RESET}")
