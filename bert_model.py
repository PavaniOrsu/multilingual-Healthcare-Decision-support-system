from transformers import pipeline

# =========================
# BIOBERT MODEL
# =========================
classifier = pipeline(
    "text-classification",
    model="dmis-lab/biobert-base-cased-v1.1"
)

# =========================
# SYMPTOM PREDICTION
# =========================
def predict_symptoms(text):

    result = classifier(text)

    label = result[0]["label"]

    confidence = result[0]["score"]

    disease_mapping = {

        "LABEL_0":
        "Common Viral Infection",

        "LABEL_1":
        "Respiratory Disorder",

        "LABEL_2":
        "Neurological Disorder",

        "LABEL_3":
        "Dermatological Disorder"
    }

    disease = disease_mapping.get(
        label,
        "General Medical Condition"
    )

    return {

        "disease": disease,

        "confidence": round(
            confidence * 100,
            2
        )
    }