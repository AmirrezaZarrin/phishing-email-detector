# demo_step4.py - train the models, test them, and try new emails.
# Run it with:  .venv\Scripts\python demo_step4.py

import ml_model

model_names = ["Decision Tree", "KNN", "Naive Bayes"]

print("Training the models on 80% of the emails...")
models = ml_model.train_models()

print(f"Tested on {len(models['y_test'])} emails the models never saw:")
for name in model_names:
    print(f"  {name} accuracy: {ml_model.test_accuracy(models, name)}%")
print("-" * 60)


def answer_text(is_phishing):
    if is_phishing:
        return "PHISHING"
    else:
        return "SAFE"


test_emails = [
    "Hi Sara, are we still meeting for lunch tomorrow at 1pm?",
    "URGENT! Your bank account is locked. Click http://bit.ly/3xYp9 "
    "immediately to verify your password! Claim your $500 refund!",
]

for email in test_emails:
    print("Email:", email)
    for name in model_names:
        is_phishing, confidence = ml_model.predict_email(email, models, name)
        print(f"  {name} says: {answer_text(is_phishing)} ({confidence}% sure)")
    print()
