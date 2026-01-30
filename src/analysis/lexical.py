import re
from math import log2

SUSPICIOUS_TLDS = {"xyz", "top", "ru", "tk"}
PHISHING_KEYWORDS = {"login", "secure", "bank", "account", "verify", "update"}

def calculate_entropy(value: str) -> float:
    if not value:
        return 0.0

    entropy = 0
    length = len(value)
    for char in set(value):
        p = value.count(char) / length
        entropy -= p * log2(p)
    return round(entropy, 2)

def lexical_analysis(parsed_url: dict) -> dict:
    score = 0
    indicators = []

    # 1️⃣ HTTPS check
    if parsed_url["scheme"] != "https":
        score += 15
        indicators.append({
            "signal": "no_https",
            "weight": 15,
            "reason": "URL does not use HTTPS",
            "category": "transport_security"
        })

    # 2️⃣ Suspicious TLD
    if parsed_url["suffix"] in SUSPICIOUS_TLDS:
        score += 20
        indicators.append({
            "signal": "suspicious_tld",
            "weight": 20,
            "reason": f"Suspicious TLD: .{parsed_url['suffix']}",
            "category": "domain_reputation"
        })

    # 3️⃣ IP instead of domain
    if parsed_url["uses_ip"]:
        score += 40
        indicators.append({
            "signal": "ip_in_url",
            "weight": 40,
            "reason": "IP address used instead of domain name",
            "category": "obfuscation"
        })

    # 4️⃣ Phishing keywords in domain
    for kw in PHISHING_KEYWORDS:
        if kw in parsed_url["domain"]:
            score += 10
            indicators.append({
                "signal": "phishing_keyword",
                "weight": 10,
                "reason": f"Keyword '{kw}' found in domain",
                "category": "social_engineering"
            })

    # 5️⃣ Excessive URL length
    if parsed_url["url_length"] > 75:
        score += 10
        indicators.append({
            "signal": "long_url",
            "weight": 10,
            "reason": "Unusually long URL",
            "category": "evasion"
        })

    # 6️⃣ High entropy domain (possible DGA)
    entropy = calculate_entropy(parsed_url["domain"])
    if entropy > 3.5:
        score += 15
        indicators.append({
            "signal": "high_entropy_domain",
            "weight": 15,
            "reason": f"High entropy domain ({entropy})",
            "category": "algorithmic_generation"
        })

    return {
        "lexical_score": score,
        "indicators": indicators
    }


