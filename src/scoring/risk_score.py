CRITICAL_SIGNALS = {
    "ip_in_url",
    "high_entropy_domain"
}

def calculate_risk(analysis_results: list) -> dict:
    total_score = 0
    critical_hits = 0
    contributors = []

    for result in analysis_results:
        score = result.get("lexical_score", 0)
        indicators = result.get("indicators", [])

        total_score += score

        for indicator in indicators:
            contributors.append({
                "signal": indicator["signal"],
                "weight": indicator["weight"],
                "category": indicator["category"],
                "reason": indicator["reason"]
            })

            if indicator["signal"] in CRITICAL_SIGNALS:
                critical_hits += 1

    # 🎯 Risk level decision (SOC strict)
    if critical_hits >= 2 or total_score >= 80:
        level = "HIGH"
    elif critical_hits == 1 or total_score >= 45:
        level = "MEDIUM"
    else:
        level = "LOW"

    # 📊 Confidence score (simple pero útil)
    confidence = min(100, total_score + (critical_hits * 15))

    return {
        "total_score": total_score,
        "risk_level": level,
        "confidence": confidence,
        "critical_indicators": critical_hits,
        "contributors": contributors
    }


