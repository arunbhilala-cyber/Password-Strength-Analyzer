# 🔐 Password Strength Analyzer

## 📌 Project Overview

Password Strength Analyzer is a Python-based cybersecurity tool that evaluates the strength of a user-entered password.

The tool analyzes different password security requirements and classifies the password as **Weak, Medium, or Strong**. It also provides suggestions to help users create stronger and more secure passwords.

This project was developed as part of my **Cyber Security Virtual Internship**.

## 🎯 Objective

The main objective of this project is to demonstrate basic password security concepts and help users understand how password complexity can improve account security.

## ✨ Features

* Checks password length
* Checks for uppercase letters (A-Z)
* Checks for lowercase letters (a-z)
* Checks for numbers (0-9)
* Checks for special characters
* Classifies passwords as Weak, Medium, or Strong
* Provides suggestions for improving weak passwords
* Password Show/Hide functionality
* Visual password strength progress bar
* Simple graphical user interface (GUI)

## 🛠️ Technologies Used

* Python 3
* Tkinter
* Regular Expressions (Regex)
* ttk Progressbar

## 📂 Project Structure

```text
Password-Strength-Analyzer/
│
├── app.py
├── main.py
└── README.md
```

### `main.py`

Contains the command-line version of the Password Strength Analyzer.

### `app.py`

Contains the graphical user interface (GUI) version of the application.

### `README.md`

Contains documentation and instructions for the project.

## ⚙️ How It Works

The application checks the entered password against five basic security requirements:

1. Password contains at least 8 characters.
2. Password contains at least one uppercase letter.
3. Password contains at least one lowercase letter.
4. Password contains at least one number.
5. Password contains at least one special character.

A score is calculated according to these checks.

### Password Strength

* **Weak:** 0-2 requirements satisfied
* **Medium:** 3-4 requirements satisfied
* **Strong:** All 5 requirements satisfied

## 🚀 How to Run

### GUI Version

Open the project folder in VS Code.

Open the terminal and run:

```bash
python app.py
```

The Password Strength Analyzer window will open.

### Command-Line Version

Run:

```bash
python main.py
```

Then enter a password when prompted.

## 🧪 Example

### Input

```text
Arun@90
```

### Result

```text
Strength: Medium
Suggestion: Use at least 8 characters.
```

### Strong Password Example

```text
Cyber@2026Strong
```

Result:

```text
Strength: Strong
Excellent! Your password meets all checks.
```

## 🔒 Security & Privacy

The application analyzes passwords locally on the user's computer.

The entered password is **not stored in a database, written to a file, or transmitted over the internet**.

For security, users should use test/example passwords rather than entering their real account passwords.

## 📚 Learning Outcomes

Through this project, I learned about:

* Password security
* Password complexity
* Regular expressions
* Input validation
* Basic cybersecurity practices
* Python GUI development using Tkinter

## 🔮 Future Improvements

The project can be further improved by adding:

* Password entropy calculation
* Common-password detection
* Password breach checking
* Password history/reuse detection
* More advanced password security recommendations

## 📜 Conclusion

The Password Strength Analyzer is a simple cybersecurity tool that demonstrates how password complexity can be evaluated programmatically. It provides users with immediate feedback and recommendations for creating stronger passwords.
