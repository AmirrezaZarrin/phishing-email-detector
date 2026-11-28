# compare_models.py - Step 5: compare the rules and the 3 AI models
# on the SAME hidden test emails, and save charts for the report.
# Run it with:  .venv\Scripts\python compare_models.py

import matplotlib.pyplot as plt
from sklearn.metrics import accuracy_score, confusion_matrix, ConfusionMatrixDisplay

import ml_model

print("Training the models (about 20 seconds)...")
models = ml_model.train_models()
y_test = models["y_test"]
X_test = models["X_test"]


# --- The rules from Steps 2 and 3, applied to the test emails ---
# Rule score = 1 point per keyword + 2 points per link warning.
# The rules say "phishing" when the email is Suspicious or worse (score >= 3).
rule_predictions = []
keyword_counts = list(X_test["keyword_count"])
link_warnings = list(X_test["link_warnings"])
for i in range(len(keyword_counts)):
    score = keyword_counts[i] + link_warnings[i] * 2
    if score >= 3:
        rule_predictions.append(1)
    else:
        rule_predictions.append(0)


# --- Collect every approach's predictions in one list ---
names = ["Rules (Steps 2-3)", "Decision Tree", "KNN", "Naive Bayes"]
all_predictions = [rule_predictions,
                   ml_model.predict_test_set(models, "Decision Tree"),
                   ml_model.predict_test_set(models, "KNN"),
                   ml_model.predict_test_set(models, "Naive Bayes")]

# Baseline: always guess "safe"
baseline = round((y_test == 0).mean() * 100, 1)

print()
print(f"Tested on {len(y_test)} hidden emails")
print(f"Baseline (always say Safe): {baseline}%")
print("-" * 72)
print(f"{'Approach':<20}{'Accuracy':>10}{'Caught':>10}{'Missed':>10}{'False alarms':>14}")

accuracies = []
for i in range(len(names)):
    accuracy = round(accuracy_score(y_test, all_predictions[i]) * 100, 1)
    accuracies.append(accuracy)

    # Confusion matrix (projects PDF, Project 2 bonus):
    #                 predicted safe    predicted phishing
    #   real safe     [correct safe,    false alarm      ]
    #   real phishing [missed,          caught           ]
    matrix = confusion_matrix(y_test, all_predictions[i])
    false_alarms = matrix[0][1]
    missed = matrix[1][0]
    caught = matrix[1][1]
    print(f"{names[i]:<20}{accuracy:>9}%{caught:>10}{missed:>10}{false_alarms:>14}")

    # Save a confusion matrix picture for the report
    display = ConfusionMatrixDisplay(matrix, display_labels=["Safe", "Phishing"])
    display.plot(cmap="Blues")
    plt.title(f"Confusion matrix - {names[i]}")
    file_name = "output/confusion_" + names[i].split()[0].lower() + ".png"
    plt.savefig(file_name)
    plt.close()

print("-" * 72)
best = names[accuracies.index(max(accuracies))]
print(f"Best approach: {best} ({max(accuracies)}%)")


# --- Bar chart of accuracy (Lecture 4: plt.bar) ---
chart_names = ["Always Safe"] + names
chart_values = [baseline] + accuracies
plt.figure(figsize=(9, 5))
plt.bar(chart_names, chart_values, color=["grey", "orange", "steelblue", "steelblue", "green"])
plt.title("Accuracy on 3,727 hidden test emails")
plt.ylabel("Accuracy (%)")
plt.ylim(0, 100)
for i in range(len(chart_values)):
    plt.text(i, chart_values[i] + 1, f"{chart_values[i]}%", ha="center")
plt.savefig("output/accuracy_comparison.png")
plt.close()

print("Charts saved in the output folder.")
