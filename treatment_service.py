def get_treatment(disease):

    treatments = {

        "Melanoma": {

            "solution":
            "Immediate dermatologist consultation is required.",

            "medication":
            "Targeted therapy or immunotherapy may be needed.",

            "precautions":
            "Avoid direct sunlight and monitor mole changes.",

            "diet":
            "Consume antioxidant-rich foods and stay hydrated."
        },

        "Basal Cell Carcinoma": {

            "solution":
            "Early surgical removal is recommended.",

            "medication":
            "Topical chemotherapy creams may help.",

            "precautions":
            "Use sunscreen regularly.",

            "diet":
            "Vitamin-rich foods may support skin repair."
        },

        "Benign Keratosis": {

            "solution":
            "Usually non-cancerous and manageable.",

            "medication":
            "Moisturizing creams may reduce irritation.",

            "precautions":
            "Avoid scratching affected area.",

            "diet":
            "Maintain healthy hydration."
        },

        "Actinic Keratosis": {

            "solution":
            "Dermatology consultation recommended.",

            "medication":
            "Cryotherapy or topical treatment may help.",

            "precautions":
            "Avoid excessive UV exposure.",

            "diet":
            "Include fruits rich in Vitamin C."
        },

        "Nevus": {

            "solution":
            "Generally harmless but monitor changes.",

            "medication":
            "No medication usually required.",

            "precautions":
            "Check for irregular borders or color changes.",

            "diet":
            "Balanced healthy diet recommended."
        },

        "Dermatofibroma": {

            "solution":
            "Usually benign and harmless.",

            "medication":
            "Treatment rarely needed.",

            "precautions":
            "Avoid skin trauma.",

            "diet":
            "Maintain overall skin health."
        }
    }

    return treatments.get(

        disease,

        {

            "solution":
            "Consult a healthcare professional.",

            "medication":
            "Not available.",

            "precautions":
            "Monitor symptoms carefully.",

            "diet":
            "Maintain healthy lifestyle."
        }
    )