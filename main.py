# main.py - Step 6: the complete Phishing Email Detector app.
# Run it with:  .venv\Scripts\python main.py
#
# It combines everything:
#   - Rules (Steps 2-3): explain WHY - highlighted keywords, bad links
#   - AI (Steps 4-5): Naive Bayes decides phishing or safe (96.3% accurate)
#   - History saved to a CSV file + statistics + pie chart (project bonus)

import os
import time
from datetime import datetime

# msvcrt is a built-in Windows library that can check the keyboard.
# We use it to know when a pasted email has finished arriving.
on_windows = os.name == "nt"
if on_windows:
    import msvcrt

import pandas as pd
import matplotlib.pyplot as plt

import rules
import ml_model

history_file = "output/history.csv"

# Ready-made emails, handy for the demo video
sample_emails = [
    "Hi team, the meeting is moved to Thursday at 10am in room 3. "
    "Please bring your project notes. Thanks, Omar",

    "Your parcel could not be delivered. Track it here: http://bit.ly/3xYp9 "
    "and pay the small fee before Friday.",

    "URGENT! Your bank account has been suspended due to unusual activity. "
    "Click http://192.168.4.12/secure-bank-login immediately to verify your "
    "password, or your account will be locked!",
]


def more_text_waiting():
    """Is more pasted text waiting to be read? (Windows only)

    When you PASTE, all lines arrive at the same moment. When a human
    types, it is much slower. So we wait a tiny moment (0.3 seconds):
    if nothing more arrives, the paste is finished.
    """
    for i in range(30):
        if msvcrt.kbhit():      # kbhit = "has a key been pressed / pasted?"
            return True
        time.sleep(0.01)
    return False


def read_email():
    """Let the user paste an email (many lines) and just press Enter."""
    print("Paste the email below and press Enter:")
    text = ""
    while True:
        line = input()
        text = text + line + "\n"
        if on_windows:
            if not more_text_waiting():
                break                 # nothing more pasted -> email complete
        elif line == "":
            break                     # other systems: an empty line ends it
    return text


def final_verdict(ai_says_phishing, rule_level):
    """Combine the AI answer and the rules into one final message."""
    rules_worried = rule_level == "Risky" or rule_level == "High Risk"
    if ai_says_phishing and rules_worried:
        return "DANGER - AI and rules both say phishing"
    elif ai_says_phishing:
        return "PHISHING - detected by AI"
    elif rules_worried:
        return "CHECK CAREFULLY - AI says safe, but rules found warning signs"
    else:
        return "SAFE"


def save_to_history(email_text, score, level, ai_result, confidence, verdict):
    """Add one row to the history CSV file (project bonus feature)."""
    preview = email_text.replace("\n", " ")[:60]
    row = pd.DataFrame([[datetime.now().strftime("%Y-%m-%d %H:%M"), preview,
                         score, level, ai_result, confidence, verdict]],
                       columns=["time", "email_preview", "rule_score", "rule_level",
                                "ai_result", "ai_confidence", "final_verdict"])
    file_exists = os.path.exists(history_file)
    # mode="a" = append to the end; write the header only the first time
    row.to_csv(history_file, mode="a", header=not file_exists, index=False)


def analyze(email_text, models):
    """Run the rules AND the AI on one email and print a full report."""
    score, level, found, highlighted, link_warnings = rules.analyze_email(email_text)
    ai_says_phishing, confidence = ml_model.predict_email(email_text, models)

    if ai_says_phishing:
        ai_result = "Phishing"
    else:
        ai_result = "Safe"
    verdict = final_verdict(ai_says_phishing, level)

    print()
    print("=" * 64)
    print("PART 1 - RULES (why is it suspicious?)")
    print("-" * 64)
    print("Highlighted email:")
    print("  " + highlighted)
    print(f"Keywords found ({len(found)}): {found}")
    print("Link warnings:")
    if len(link_warnings) == 0:
        print("  none")
    for warning in link_warnings:
        print("  -", warning)
    print(f"Rule score: {score} points -> {level}")
    print()
    print("PART 2 - AI MODEL (Naive Bayes, trained on 14,907 real emails)")
    print("-" * 64)
    print(f"AI says: {ai_result.upper()} ({confidence}% sure)")
    print()
    print("=" * 64)
    print("FINAL VERDICT:", verdict)
    print("=" * 64)

    save_to_history(email_text, score, level, ai_result, confidence, verdict)
    print("(saved to history)")


def show_statistics():
    """Show totals from the history file and draw a pie chart."""
    if not os.path.exists(history_file):
        print("No emails checked yet.")
        return

    history = pd.read_csv(history_file)
    total = len(history)
    ai_phishing = (history["ai_result"] == "Phishing").sum()
    high_risk = (history["rule_level"] == "High Risk").sum()

    print()
    print(f"Total emails checked:         {total}")
    print(f"AI said phishing:             {ai_phishing}")
    print(f"Rules said High Risk:         {high_risk}")
    print()
    print("Final verdicts:")
    print(history["final_verdict"].value_counts().to_string())

    # Pie chart (Lecture 4: plt.pie)
    counts = history["final_verdict"].value_counts()
    short_labels = []
    for label in counts.index:
        short_labels.append(label.split(" - ")[0])   # "DANGER - ..." -> "DANGER"
    plt.pie(counts.values, labels=short_labels, autopct="%1.0f%%")
    plt.title(f"Results of {total} checked emails")
    plt.savefig("output/history_pie_chart.png")
    print("Pie chart saved to output/history_pie_chart.png (close the window to continue)")
    plt.show()


def show_menu():
    print()
    print("========== PHISHING EMAIL DETECTOR ==========")
    print("1. Check an email (paste it)")
    print("2. Try a sample email")
    print("3. Add a new phishing keyword")
    print("4. View all keywords")
    print("5. Show statistics and chart")
    print("6. Exit")


# ---------------- Program starts here ----------------
print("Loading the AI model, please wait about 20 seconds...")
models = ml_model.train_models()
print(f"AI model ready. Accuracy on hidden test emails: "
      f"{ml_model.test_accuracy(models, 'Naive Bayes')}%")

while True:
    show_menu()
    choice = input("Choose an option (1-6): ")

    if choice == "1":
        email_text = read_email()
        if email_text.strip() == "":
            print("The email is empty.")
        else:
            analyze(email_text, models)

    elif choice == "2":
        for i in range(len(sample_emails)):
            print(f"{i + 1}. {sample_emails[i][:70]}...")
        number = input("Which sample (1-3)? ")
        if number == "1" or number == "2" or number == "3":
            email_text = sample_emails[int(number) - 1]
            print("Email:", email_text)
            analyze(email_text, models)
        else:
            print("Please enter 1, 2 or 3.")

    elif choice == "3":
        new_word = input("New keyword: ")
        if rules.add_keyword(rules.phishing_keywords, new_word):
            print(f"Added. The rules now check {len(rules.phishing_keywords)} keywords.")
        else:
            print("Not added (empty, or already in the list).")

    elif choice == "4":
        print(f"{len(rules.phishing_keywords)} keywords:")
        print(rules.phishing_keywords)

    elif choice == "5":
        show_statistics()

    elif choice == "6":
        print("Goodbye! Stay safe online.")
        break

    elif choice == "":
        continue          # an extra Enter press - just show the menu again

    else:
        print("Invalid choice, please enter a number from 1 to 6.")
