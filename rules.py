# rules.py - Step 2: the rule-based phishing detector.
#
# Idea (from the project brief):
#   1. Scan the email for suspicious keywords and count them.
#   2. Each keyword found adds 1 point to the risk score.
#   3. Turn the score into a risk level: Safe / Suspicious / High Risk.
#   4. Highlight the suspicious words so the user can see WHY.
#   5. Step 3: add points for dangerous links (see links.py).

import links


# Words that often appear in phishing emails (Cyber Security lecture:
# "urgent email", fake bank websites, stealing passwords).
# All lowercase, because we lowercase the email before comparing.
phishing_keywords = [
    "urgent", "immediately", "verify", "confirm", "password",
    "bank", "account", "login", "click", "suspended",
    "locked", "security", "update", "winner", "prize",
    "free", "limited", "expire",
]

# Punctuation we remove from words, so "URGENT!" becomes "urgent".
punctuation = ".,!?;:'\"()[]{}<>-_/\\@#$%^&*+=~`|"


def clean_word(word):
    """Lowercase a word and remove punctuation (projects PDF, Project 13)."""
    word = word.lower()
    cleaned = ""
    for character in word:
        if character not in punctuation:
            cleaned = cleaned + character
    return cleaned


def find_keywords(email_text, keywords):
    """Return a list of every suspicious keyword found (repeats included)."""
    found = []
    words = email_text.split()          # tokenize: split the text into words
    for word in words:
        cleaned = clean_word(word)
        if cleaned in keywords:
            found.append(cleaned)
    return found


def classify_risk(score):
    """Turn a score into a level. Thresholds come from the project brief."""
    if score < 3:
        return "Safe"
    elif score <= 5:
        return "Suspicious"
    elif score <=8:
        return "Risky"
    else:
        return "High Risk"


def highlight_keywords(email_text, keywords):
    """Rebuild the email with suspicious words shown like [URGENT]."""
    result = ""
    words = email_text.split()
    for word in words:
        if clean_word(word) in keywords:
            result = result + "[" + word.upper() + "] "
        else:
            result = result + word + " "
    return result


def analyze_email(email_text, keywords=phishing_keywords):
    """Run all the rules and return 5 results at once (Lecture 4)."""
    found = find_keywords(email_text, keywords)
    keyword_score = len(found)          # each keyword = 1 point
    link_score, link_warnings = links.check_links(email_text)   # Step 3
    score = keyword_score + link_score
    level = classify_risk(score)
    highlighted = highlight_keywords(email_text, keywords)
    return score, level, found, highlighted, link_warnings


def add_keyword(keywords, new_word):
    """Let the user add a new keyword. Returns True if it was added."""
    new_word = clean_word(new_word)
    if new_word == "" or new_word in keywords:
        return False
    keywords.append(new_word)
    return True
