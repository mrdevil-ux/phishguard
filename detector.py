import re

def check_phishing(url):
    score = 0
    reasons = []

    if "@" in url:
        score += 1
        reasons.append("URL contains @ symbol")

    if url.count("-") > 2:
        score += 1
        reasons.append("Too many hyphens in URL")

    if not url.startswith("https"):
        score += 1
        reasons.append("Website is not using HTTPS")

    if re.search(r"\d+\.\d+\.\d+\.\d+", url):
        score += 1
        reasons.append("IP address used instead of domain")

    keywords = ["login", "verify", "bank", "free", "secure"]
    if any(word in url.lower() for word in keywords):
        score += 1
        reasons.append("Suspicious keywords found")

    if score >= 3:
        return "PHISHING", reasons
    else:
        return "SAFE", reasons
