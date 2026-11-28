# 🎣 Phishing Email Detector: Rules + AI

A Python command-line tool that checks whether an email is a **phishing scam**.
It combines **hand-written security rules** (which explain *why* an email is suspicious)
with **machine learning models** trained on 18,634 real emails (which decide *how likely* it is phishing).

> Built for **CSIT040: Modern Computing Skills** (Autumn 2026), Project 10: *Phishing Email Detector with Risk Scoring*.

![Accuracy comparison](output/accuracy_comparison.png)

---

## ✨ Features

- **Keyword detection:** finds phishing words like *urgent*, *verify* and *password*, and highlights them as `[URGENT]`
- **Link checks:** flags short links (`bit.ly`), raw IP addresses, unencrypted `http://` and fake-looking site names
- **Risk score and level:** Safe / Suspicious / Risky / High Risk
- **AI prediction:** a Naive Bayes model (96.3% accurate) gives *Phishing* or *Safe* with a confidence %
- **Final verdict:** combines the rules and the AI (for example, *"CHECK CAREFULLY: AI says safe, but rules found warning signs"*)
- **Custom keywords:** add your own phishing words while the program runs
- **History and statistics:** every check is saved to a CSV file, with totals and a pie chart
- **Model comparison:** rules vs Decision Tree vs KNN vs Naive Bayes, with confusion matrices

## 🖥️ Example

```
PART 1 - RULES (why is it suspicious?)
----------------------------------------------------------------
Highlighted email:
  [URGENT!] Your [BANK] [ACCOUNT] has been [SUSPENDED] due to unusual activity.
  [CLICK] http://192.168.4.12/secure-bank-login [IMMEDIATELY] to [VERIFY] your [PASSWORD,] ...
Keywords found (10): ['urgent', 'bank', 'account', 'suspended', 'click', ...]
Link warnings:
  - 192.168.4.12 is a raw IP address, not a real website name
  - 192.168.4.12 uses http:// (not encrypted), not https://
Rule score: 14 points -> High Risk

PART 2 - AI MODEL (Naive Bayes, trained on 14,907 real emails)
----------------------------------------------------------------
AI says: PHISHING (100.0% sure)

================================================================
FINAL VERDICT: DANGER - AI and rules both say phishing
================================================================
```

## 🧠 How it works

```
            Email text
                │
     ┌──────────┴───────────┐
     ▼                      ▼
  RULES (explain why)    AI MODEL (decide)
  • 18 phishing keywords  • Naive Bayes reads every word
    (+1 point each)       • learned from 14,907 labelled
  • 4 link checks           real emails
    (+2 points each)      • gives Phishing / Safe + confidence
  • score → risk level
     └──────────┬───────────┘
                ▼
          FINAL VERDICT
```

1. **Rules (Steps 2–3):** the email is split into words (tokenization), each word is lowercased and its punctuation removed, then compared with a keyword list. Links are found and checked for short-link services, IP addresses, `http://` and fake words in the site name.
2. **Features (Step 4):** each email becomes 7 numbers (keyword count, links, link warnings, `!` count, `$` count, word count, keyword rate) so the Decision Tree and KNN can learn from them.
3. **Models (Steps 4–5):** trained with supervised learning on 80% of the dataset and tested on the 20% they never saw.
4. **App (Step 6):** a menu-driven program that shows both the rules and the AI result.

## 📊 Results

Tested on **3,727 hidden emails** that none of the models saw during training:

| Approach | Accuracy | Phishing caught | Phishing missed | False alarms |
|---|---|---|---|---|
| Always say "Safe" (baseline) | 59.3% | 0 | 1,518 | 0 |
| Rules only (keywords + links) | 58.7% | 401 | 1,117 | 421 |
| KNN (k = 9, 7 features) | 77.9% | 1,087 | 431 | 393 |
| Decision Tree (depth 8, 7 features) | 79.6% | 1,066 | 452 | 310 |
| **Naive Bayes (all words)** | **96.3%** | **1,481** | **37** | **102** |

**Key findings**
- Fixed rules alone did **no better than guessing**: many real safe emails (newsletters) also contain links, `$` signs and words like "account".
- The Decision Tree and KNN learned from the **same clues** as the rules and gained about 20 points of accuracy.
- Naive Bayes, the classic spam-filter algorithm, reads **every word** and let only **37 out of 1,518** phishing emails through.
- An unlimited-depth Decision Tree scored *lower* (78.7%) than depth 8: **overfitting**.

| Rules | Naive Bayes |
|---|---|
| ![Rules confusion matrix](output/confusion_rules.png) | ![Naive Bayes confusion matrix](output/confusion_naive.png) |

## 🚀 Getting started

**Requirements:** Python 3.10+ on Windows, macOS or Linux.

```bash
# 1. Create a virtual environment and install the libraries
python -m venv .venv
.venv\Scripts\activate          # Windows  (macOS/Linux: source .venv/bin/activate)
pip install -r requirements.txt

# 2. Download the dataset (52 MB) into the data/ folder
#    https://huggingface.co/datasets/zefang-liu/phishing-email-dataset
#    -> save it as data/Phishing_Email.csv

# 3. Turn every email into features (once, about 15 seconds)
python build_features.py

# 4. Run the app
python main.py
```

To paste an email: choose option **1**, paste it, and press **Enter**.

Optional:
```bash
python explore_data.py      # look at the dataset
python compare_models.py    # compare all approaches and recreate the charts
```

## 📁 Project structure

| File | Purpose |
|---|---|
| `main.py` | The app: menu, analysis report, history, statistics |
| `rules.py` | Keyword detection, risk score, risk level, highlighting |
| `links.py` | Finds links and checks them for warning signs |
| `features.py` | Turns an email into 7 numbers for the ML models |
| `ml_model.py` | Trains and uses Decision Tree, KNN and Naive Bayes |
| `build_features.py` | Builds `data/features.csv` from the dataset |
| `compare_models.py` | Compares all approaches and saves the charts |
| `explore_data.py` | Explores the dataset (size, labels, baseline) |
| `demo_step2.py` – `demo_step4.py` | Small demos of each development step |
| `check_setup.py` | Checks that the libraries are installed |

## ⚠️ Limitations and future work

- **Dataset age:** many safe emails come from an old company mailbox, so accuracy on modern emails is probably lower. Retraining on newer data would help.
- **Overconfident percentages:** Naive Bayes often reports values close to 100%. Trust its answer more than its exact confidence number.
- **Rules can be avoided:** a scammer can avoid every keyword or use a clean-looking domain such as `paypal-help.com`.
- **Ideas:** check the sender's address, compare link text with the real link target, add a graphical interface or a browser extension, and save the trained model instead of retraining at startup.

## 📚 Dataset and credits

- Dataset: [Phishing Email Detection](https://www.kaggle.com/datasets/subhajournal/phishingemails) by *Cyber Cop* on Kaggle, via the [Hugging Face copy](https://huggingface.co/datasets/zefang-liu/phishing-email-dataset) (LGPL-3.0), with 18,650 emails labelled *Safe Email* / *Phishing Email*.
- Libraries: [pandas](https://pandas.pydata.org/), [scikit-learn](https://scikit-learn.org/), [matplotlib](https://matplotlib.org/).

## 👥 Team

CSIT040 Modern Computing Skills, Autumn 2026

<!-- Add your team members' names here -->
