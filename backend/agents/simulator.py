def simulate(plan):
    base = {
        "Email": (0.05, 0.20),
        "LinkedIn": (0.01, 0.08),
        "Google Ads": (0.02, 0.10),
        "Instagram": (0.015, 0.06)
    }

    total = 0

    for ch in plan.get("channels", []):
        name = ch.get("name", "") if isinstance(ch, dict) else str(ch)
        ctr, cvr = base.get(name, (0.01, 0.05))
        total += ctr * cvr

    predicted = round(total * 100, 2)
    target = 22

    gap = round(predicted - target, 2)

    risk = "Low"
    if gap < -3:
        risk = "High"
    elif gap < 0:
        risk = "Medium"

    return {
        "predicted_conversion_rate": predicted,
        "target_conversion_rate": target,
        "gap": gap,
        "risk_level": risk,
        "recommendations": [
            "Increase email focus",
            "Add retargeting ads"
        ]
    }