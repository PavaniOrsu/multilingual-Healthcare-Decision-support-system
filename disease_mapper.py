# =========================
# DISEASE MAPPING ENGINE
# =========================

DISEASE_MAP = {

    "Low":
    "Benign Skin Lesion",

    "Moderate":
    "Actinic Keratosis",

    "High":
    "Melanoma",

    "Critical":
    "Aggressive Malignant Tumor"
}


def map_disease(severity):

    return DISEASE_MAP.get(
        severity,
        "General Medical Condition"
    )