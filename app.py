import tkinter as tk
from tkinter import ttk
import re


def analyze_password():
    password = password_entry.get()
    score = 0
    suggestions = []

    if len(password) >= 8:
        score += 1
    else:
        suggestions.append("• Use at least 8 characters")

    if re.search(r"[A-Z]", password):
        score += 1
    else:
        suggestions.append("• Add an uppercase letter (A-Z)")

    if re.search(r"[a-z]", password):
        score += 1
    else:
        suggestions.append("• Add a lowercase letter (a-z)")

    if re.search(r"\d", password):
        score += 1
    else:
        suggestions.append("• Add a number (0-9)")

    if re.search(r"[!@#$%^&*(),.?\":{}|<>]", password):
        score += 1
    else:
        suggestions.append("• Add a special character")

    progress["value"] = score * 20

    if not password:
        strength_label.config(text="Enter a password")
    elif score <= 2:
        strength_label.config(text="Strength: Weak")
    elif score <= 4:
        strength_label.config(text="Strength: Medium")
    else:
        strength_label.config(text="Strength: Strong")

    if suggestions:
        suggestion_label.config(
            text="Suggestions:\n" + "\n".join(suggestions)
        )
    else:
        suggestion_label.config(
            text="Excellent! Your password meets all checks."
        )


def toggle_password():
    if password_entry.cget("show") == "*":
        password_entry.config(show="")
        show_button.config(text="Hide")
    else:
        password_entry.config(show="*")
        show_button.config(text="Show")


root = tk.Tk()
root.title("Password Strength Analyzer")
root.geometry("600x500")
root.resizable(False, False)

title = tk.Label(
    root,
    text="Password Strength Analyzer",
    font=("Arial", 22, "bold")
)
title.pack(pady=(35, 5))

subtitle = tk.Label(
    root,
    text="Cyber Security Password Analysis Tool",
    font=("Arial", 11)
)
subtitle.pack(pady=(0, 30))

input_frame = tk.Frame(root)
input_frame.pack()

password_entry = tk.Entry(
    input_frame,
    width=32,
    font=("Arial", 14),
    show="*"
)
password_entry.pack(side=tk.LEFT, padx=5)

show_button = tk.Button(
    input_frame,
    text="Show",
    command=toggle_password
)
show_button.pack(side=tk.LEFT)

analyze_button = tk.Button(
    root,
    text="Analyze Password",
    font=("Arial", 12, "bold"),
    command=analyze_password
)
analyze_button.pack(pady=20)

strength_label = tk.Label(
    root,
    text="Strength: -",
    font=("Arial", 16, "bold")
)
strength_label.pack(pady=10)

progress = ttk.Progressbar(
    root,
    orient="horizontal",
    length=400,
    mode="determinate",
    maximum=100
)
progress.pack(pady=10)

suggestion_label = tk.Label(
    root,
    text="Enter a password to begin analysis.",
    font=("Arial", 11),
    justify="left",
    wraplength=450
)
suggestion_label.pack(pady=25)

footer = tk.Label(
    root,
    text="Educational Cybersecurity Project",
    font=("Arial", 9)
)
footer.pack(side=tk.BOTTOM, pady=20)

root.mainloop()