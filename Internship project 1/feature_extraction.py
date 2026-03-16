import re

def extract_features(url, explain=False):
    features = []
    reasons = []

    # 1. Long URL
    if len(url) > 75:
        features.append(1)
        reasons.append("Unusually long URL")
    else:
        features.append(0)

    # 2. IP address in URL
    if re.search(r"\d+\.\d+\.\d+\.\d+", url):
        features.append(1)
        reasons.append("IP address used instead of domain name")
    else:
        features.append(0)

    # 3. '@' symbol
    if "@" in url:
        features.append(1)
        reasons.append("URL contains '@' symbol")
    else:
        features.append(0)

    # 4. No HTTPS
    if not url.startswith("https"):
        features.append(1)
        reasons.append("No HTTPS encryption")
    else:
        features.append(0)

    # 5. Suspicious keywords
    suspicious_words = ["login", "verify", "bank", "update", "free"]
    if any(word in url.lower() for word in suspicious_words):
        features.append(1)
        reasons.append("Contains suspicious keywords")
    else:
        features.append(0)

    # 6. Too many dots
    if url.count(".") > 3:
        features.append(1)
        reasons.append("Excessive number of dots in URL")
    else:
        features.append(0)

    return (features, reasons) if explain else features
