# =========================
# RECOMMENDATION ENGINE
# =========================

def get_recommendation(severity):

    recommendations = {

        "Low":
        "Maintain healthy lifestyle and perform regular monitoring.",

        "Moderate":
        "Schedule dermatologist consultation and diagnostic tests.",

        "High":
        "Immediate specialist consultation recommended.",

        "Critical":
        "Urgent hospitalization and advanced diagnostics required."
    }

    return recommendations.get(
        severity,
        "Consult healthcare professional."
    )