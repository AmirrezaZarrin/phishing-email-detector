# demo_step2.py - try the rule-based detector on 3 sample emails.
# Run it with:  .venv\Scripts\python demo_step2.py

import rules

test_emails = [
    "Hi Sara, are we still meeting for lunch tomorrow at 1pm?",
    "Your account will be suspended. Please verify your login details.",
    "URGENT! Your bank account is locked. Click here immediately to "
    "verify your password or it will expire today!",
]

for email in test_emails:
    score, level, found, highlighted, link_warnings = rules.analyze_email(email)
    print("Email:      ", email)
    print("Highlighted:", highlighted)
    print(f"Keywords:    {found}")
    print(f"Score: {score} points  ->  {level}")
    print("-" * 60)

# Adding a new keyword
added = rules.add_keyword(rules.phishing_keywords, "Gift")
print(f"Added 'gift' as a keyword: {added}")
print(f"Total keywords now: {len(rules.phishing_keywords)}")
