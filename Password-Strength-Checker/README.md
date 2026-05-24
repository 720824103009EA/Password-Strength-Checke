# 🔐 Password Strength Checker

A beginner-friendly **Python** application that evaluates the strength of any password
using regular expressions, entropy calculation and common-password detection.
Built as part of a **Cybersecurity Internship Project**.

---

## 🎯 Objective
Help users understand what makes a password strong by analysing their input and
providing actionable suggestions to improve it.

## ✨ Features
- ✅ Length, uppercase, lowercase, number and special-character checks
- ✅ Common / leaked password detection
- ✅ Strength score (0–10) and classification (Very Weak → Very Strong)
- ✅ Personalised improvement suggestions
- ✅ Shannon entropy calculation (bonus)
- ✅ Strong password generator (bonus)
- ✅ Colored terminal output (bonus)
- ✅ Save analysis report to a text file (bonus)
- ✅ Retry / menu loop with clean exit
- ✅ Pure Python standard library — **no external dependencies**

## 🛠️ Technologies Used
- **Python 3.8+**
- Standard library: `re`, `string`, `math`, `random`, `getpass`, `os`

## 📦 Installation
```bash
# 1. Clone the repository
git clone https://github.com/<your-username>/Password-Strength-Checker.git
cd Password-Strength-Checker

# 2. (Optional) create a virtual environment
python -m venv venv
source venv/bin/activate        # Linux / macOS
venv\Scripts\activate           # Windows

# 3. Install requirements (none required, but file is provided)
pip install -r requirements.txt
```

## ▶️ How to Run
```bash
python password_checker.py
```

You will see an interactive menu:
```
==================================================
       PASSWORD STRENGTH CHECKER
==================================================
Menu:
  1. Check a password
  2. Generate a strong password
  3. Exit
```

## 🖥️ Example Output
```
Password Entered : ********
Length           : 8
Uppercase        : True
Lowercase        : True
Numbers          : True
Special Chars    : False
Common Password  : False
Entropy (bits)   : 47.63
Score            : 6/10
Strength         : Moderate

Suggestions:
  - Use 12 or more characters for stronger security.
  - Add special characters (e.g. !, @, #, $, %).
```

## 📚 Learning Outcomes
- Practical use of **regular expressions** in security.
- Designing a **scoring algorithm** for password quality.
- Understanding **entropy** as a measure of randomness.
- Writing **modular**, **commented**, **beginner-friendly** Python code.
- Awareness of **common-password attacks** and mitigation.

## 🚀 Uploading to GitHub
```bash
git init
git add .
git commit -m "Initial commit – Password Strength Checker"
git branch -M main
git remote add origin https://github.com/<your-username>/Password-Strength-Checker.git
git push -u origin main
```

## 📁 Folder Structure
```
Password-Strength-Checker/
├── password_checker.py
├── README.md
├── requirements.txt
├── report.docx
├── sample_passwords.txt
└── screenshots/
    ├── output1.png
    └── output2.png
```

---
© Cybersecurity Internship — 2026
