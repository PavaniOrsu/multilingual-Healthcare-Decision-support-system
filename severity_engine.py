# =========================
# SEVERITY ENGINE
# =========================

def get_severity(score):

    if score < 25:
        return "Low"

    elif score < 50:
        return "Moderate"

    elif score < 75:
        return "High"

    return "Critical"