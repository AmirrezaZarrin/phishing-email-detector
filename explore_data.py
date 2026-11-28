# explore_data.py - Step 4a: look at the dataset BEFORE training anything.
# Run it with:  .venv\Scripts\python explore_data.py

import pandas as pd

# Load the CSV file into a pandas table (a "DataFrame")
data = pd.read_csv("data/Phishing_Email.csv")

print("Number of emails (rows):", len(data))
print("Columns:", list(data.columns))
print()

# How many emails of each type?
print("Emails per label:")
print(data["Email Type"].value_counts())
print()

# Are there empty emails? (missing values - projects PDF, Project 16)
print("Missing email texts:", data["Email Text"].isnull().sum())
print()

# Percentage of each type - the "always guess Safe" baseline
safe_percent = (data["Email Type"] == "Safe Email").mean() * 100
print(f"Safe emails: {round(safe_percent, 1)}%")
print("So a 'model' that always says Safe is already right this often.")
print("Our real models must beat that number to be useful.")
