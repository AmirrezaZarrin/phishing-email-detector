# features.py - Step 4b: turn an email into numbers a model can learn from.
#
# A machine learning model cannot read text. It only understands numbers.
# So we describe every email with a list of 7 numbers ("features"),
# reusing the rules we wrote in Steps 2 and 3.

import rules
import links

feature_names = [
    "keyword_count",     # phishing keywords found (Step 2)
    "link_count",        # number of links (Step 3)
    "link_warnings",     # problems found in those links (Step 3)
    "exclamation_count", # "!" - scammers like to shout
    "money_count",       # "$" signs - prizes, payments
    "word_count",        # how long the email is
    "keyword_rate",      # keywords per 100 words
]


def email_features(email_text):
    """Return the 7 feature numbers for one email, as a list."""
    keyword_count = len(rules.find_keywords(email_text, rules.phishing_keywords))
    link_count = len(links.find_links(email_text))
    link_score, warnings = links.check_links(email_text)
    exclamation_count = email_text.count("!")
    money_count = email_text.count("$")
    word_count = len(email_text.split())

    # Avoid dividing by zero for an empty email
    if word_count == 0:
        keyword_rate = 0
    else:
        keyword_rate = round(keyword_count / word_count * 100, 2)

    return [keyword_count, link_count, len(warnings), exclamation_count,
            money_count, word_count, keyword_rate]
