#!/usr/bin/env python3
# scores a password and says why, like the checklists websites use
# usage: python3 password_check.py          (it asks for the password)
#        python3 password_check.py hunter2  (pass it straight in)
import re
import sys

# tiny list for demo - real lists have millions
COMMON = {
    "password", "123456", "12345678", "qwerty", "letmein", "admin",
    "welcome", "iloveyou", "monkey", "dragon", "football", "abc123",
    "111111", "password1",
}


def check(pw):
    points = 0
    tips = []
    if len(pw) >= 8:
        points += 1
    else:
        tips.append("make it at least 8 characters")
    if len(pw) >= 12:
        points += 1
    else:
        tips.append("12+ characters is even better")
    if re.search(r"[a-z]", pw):
        points += 1
    else:
        tips.append("add a lowercase letter")
    if re.search(r"[A-Z]", pw):
        points += 1
    else:
        tips.append("add an uppercase letter")
    if re.search(r"\d", pw):
        points += 1
    else:
        tips.append("add a number")
    if re.search(r"[^a-zA-Z0-9]", pw):
        points += 1
    else:
        tips.append("add a symbol")
    if pw.lower() in COMMON:
        points = 0
        tips = ["this is one of the most common passwords there is"]
    return points, tips


def label(points):
    if points <= 2:
        return "weak"
    if points <= 4:
        return "ok"
    return "strong"


def main():
    pw = sys.argv[1] if len(sys.argv) > 1 else input("password to check: ")
    points, tips = check(pw)
    print(f"score: {points}/6 ({label(points)})")
    for t in tips:
        print(f"  - {t}")


if __name__ == "__main__":
    main()
