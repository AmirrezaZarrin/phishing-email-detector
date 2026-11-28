# Step 1 - check that every library this project needs is installed.
# Run it with:  .venv\Scripts\python check_setup.py

import pandas as pd               # data analysis (Lecture 4)
import matplotlib                 # charts (Lecture 4)
import sklearn                    # machine learning models (Projects PDF: KNN, Decision Tree)

print("Setup check")
print(f"pandas version:       {pd.__version__}")
print(f"matplotlib version:   {matplotlib.__version__}")
print(f"scikit-learn version: {sklearn.__version__}")
print()
print("All libraries are ready. We can start building!")
