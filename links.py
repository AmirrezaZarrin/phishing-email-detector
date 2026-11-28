# links.py - Step 3: check the links (URLs) inside an email.
#
# Cyber Security lecture: "User receives urgent email -> clicks link"
# and "Someone creates a fake bank website to steal passwords".
# Phishing emails need you to CLICK, so the links are the strongest clue.
#
# Each problem found in a link adds 2 points (a bad link is a stronger
# warning sign than a single word, so it counts double).

link_points = 2

# Short-link services hide the real website address.
shortener_sites = ["bit.ly", "tinyurl.com", "goo.gl", "t.co", "is.gd"]

# Words scammers put in fake website names, e.g. "secure-bank-verify.com".
fake_site_words = ["login", "verify", "secure", "account", "update", "bank"]

digits = "0123456789"


def find_links(email_text):
    """Return a list of the words in the email that look like links."""
    links = []
    for word in email_text.split():
        word = word.lower()
        if "http" in word or "www." in word:
            links.append(word)
    return links


def get_domain(link):
    """Get the website name from a link.

    "http://secure-bank.com/login".split("/") gives
    ["http:", "", "secure-bank.com", "login"]  ->  the name is at index 2.
    """
    parts = link.split("/")
    if "//" in link:
        return parts[2]
    else:
        return parts[0]        # links like "www.site.com/page"


def check_links(email_text):
    """Check every link. Return the link score and a list of warnings."""
    warnings = []
    for link in find_links(email_text):
        domain = get_domain(link)

        if domain in shortener_sites:
            warnings.append(f"{domain} is a short link that hides the real website")

        if domain != "" and domain[0] in digits:
            warnings.append(f"{domain} is a raw IP address, not a real website name")

        if "http://" in link:
            warnings.append(f"{domain} uses http:// (not encrypted), not https://")

        for word in fake_site_words:
            if word in domain:
                warnings.append(f"{domain} contains '{word}' - looks like a fake site")
                break          # one warning per domain is enough

    link_score = len(warnings) * link_points
    return link_score, warnings
