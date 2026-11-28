# build_features.py - Step 4c: compute the features for ALL 18,650 emails once
# and save them to data/features.csv, so training later is fast.
# Run it with:  .venv\Scripts\python build_features.py   (takes about 30 seconds)

import pandas as pd
import features

data = pd.read_csv("data/Phishing_Email.csv")

# Handle missing values (projects PDF, Project 16): drop the empty emails
data = data.dropna(subset=["Email Text"])
print("Emails after removing empty ones:", len(data))

texts = list(data["Email Text"])
labels = list(data["Email Type"])

rows = []
for i in range(len(texts)):
    row = features.email_features(texts[i])

    # The label: 1 = phishing, 0 = safe
    if labels[i] == "Phishing Email":
        row.append(1)
    else:
        row.append(0)
    rows.append(row)

    if i % 5000 == 0:
        print(f"  processed {i} emails...")

table = pd.DataFrame(rows, columns=features.feature_names + ["is_phishing"])
table.to_csv("data/features.csv", index=False)

print("Saved data/features.csv")
print(table.head())
