# demo_step3.py - keywords + link checks together.
# Run it with:  .venv\Scripts\python demo_step3.py

import rules

test_emails = [
    "Hi Sara, the lecture slides are at https://moodle.example.edu/csit040 see you Monday",
    # No phishing keywords at all - Step 2 alone would call this Safe:
    "Your parcel is waiting. Track it here: http://bit.ly/3xYp9 before Friday",
    "Dear customer, please verify your account at "
    "http://192.168.4.12/secure-bank-login now",
]

for email in test_emails:
    score, level, found, highlighted, link_warnings = rules.analyze_email(email)
    print("Email:   ", email)
    print(f"Keywords: {found}")
    print("Link warnings:")
    if len(link_warnings) == 0:
        print("   none")
    for warning in link_warnings:
        print("   -", warning)
    print(f"Score: {score} points  ->  {level}")
    print("-" * 60)
