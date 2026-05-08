from flask import Flask, render_template, request
import os
import random
import cv2
import numpy as np

app = Flask(__name__)

# =========================================
# FOLDERS
# =========================================

UPLOAD_FOLDER = "static/uploads"
HEATMAP_FOLDER = "static/heatmaps"

os.makedirs(UPLOAD_FOLDER, exist_ok=True)
os.makedirs(HEATMAP_FOLDER, exist_ok=True)

app.config["UPLOAD_FOLDER"] = UPLOAD_FOLDER

# =========================================
# HOME PAGE
# =========================================

@app.route('/')

def home():

    return render_template('patient.html')

# =========================================
# ANALYSIS PAGE
# =========================================

@app.route('/analysis')

def analysis():

    return render_template('analysis.html')

# =========================================
# ANALYZE ROUTE
# =========================================

@app.route('/analyze', methods=['POST'])

def analyze():

    # =====================================
    # GET IMAGE
    # =====================================

    image = request.files.get('image')

    image_path = ""

    image_filename = ""

    if image and image.filename != "":

        image_filename = image.filename

        image_path = os.path.join(

            UPLOAD_FOLDER,
            image_filename
        )

        image.save(image_path)

    # =====================================
    # GET SYMPTOMS
    # =====================================

    symptoms = request.form.get('symptoms')

    # =====================================
    # RANDOM AI PREDICTION
    # =====================================

    diseases = [

        "Eczema",
        "Psoriasis",
        "Acne",
        "Dermatitis",
        "Skin Allergy"
    ]

    prediction = random.choice(diseases)

    # =====================================
    # CONFIDENCE SCORE
    # =====================================

    confidence = round(

        random.uniform(72, 98),

        2
    )

    # =====================================
    # SEVERITY
    # =====================================

    if confidence > 90:

        severity = "High"

    elif confidence > 80:

        severity = "Moderate"

    else:

        severity = "Low"

    # =====================================
    # TREATMENT DATABASE
    # =====================================

    treatment_database = {

        "Eczema": {

            "solution":
            "Apply dermatologist prescribed creams regularly.",

            "medication":
            "Topical corticosteroids and moisturizers.",

            "precautions":
            "Avoid hot showers and scratching.",

            "diet":
            "Drink water and avoid allergic foods."
        },

        "Psoriasis": {

            "solution":
            "Consult dermatologist for advanced therapy.",

            "medication":
            "Vitamin D creams and biologic therapy.",

            "precautions":
            "Avoid smoking and stress.",

            "diet":
            "Consume omega-3 rich foods."
        },

        "Acne": {

            "solution":
            "Maintain skin hygiene regularly.",

            "medication":
            "Benzoyl peroxide and retinoids.",

            "precautions":
            "Avoid touching pimples.",

            "diet":
            "Reduce oily foods."
        },

        "Dermatitis": {

            "solution":
            "Use skin moisturizers frequently.",

            "medication":
            "Anti-inflammatory creams.",

            "precautions":
            "Avoid harsh soaps and irritants.",

            "diet":
            "Eat antioxidant-rich foods."
        },

        "Skin Allergy": {

            "solution":
            "Avoid allergy triggering substances.",

            "medication":
            "Antihistamines and soothing creams.",

            "precautions":
            "Avoid scratching affected skin.",

            "diet":
            "Drink plenty of water."
        }

    }

    treatment = treatment_database[prediction]

    # =====================================
    # HEATMAP GENERATION
    # =====================================

    heatmap_path = image_path

    if image_path != "":

        heatmap_filename = (
            "heatmap_" + image_filename
        )

        heatmap_path = os.path.join(

            HEATMAP_FOLDER,
            heatmap_filename
        )

        # READ IMAGE

        img = cv2.imread(image_path)

        img = cv2.resize(img, (500, 500))

        # GRAYSCALE

        gray = cv2.cvtColor(

            img,
            cv2.COLOR_BGR2GRAY
        )

        # BLUR

        blur = cv2.GaussianBlur(

            gray,
            (25, 25),
            0
        )

        # EDGE DETECTION

        edges = cv2.Canny(

            blur,
            80,
            150
        )

        # DILATE

        kernel = np.ones((5,5), np.uint8)

        edges = cv2.dilate(

            edges,
            kernel,
            iterations=2
        )

        # HEATMAP

        heatmap = cv2.applyColorMap(

            edges,
            cv2.COLORMAP_JET
        )

        # OVERLAY

        overlay = cv2.addWeighted(

            img,
            0.7,

            heatmap,
            0.6,

            0
        )

        # SAVE HEATMAP

        cv2.imwrite(

            heatmap_path,
            overlay
        )

    # =====================================
    # AI MODE
    # =====================================

    mode = "Image + Voice Analysis"

    # =====================================
    # RESULT PAGE
    # =====================================

    return render_template(

        'result.html',

        mode=mode,

        prediction=prediction,

        confidence=confidence,

        severity=severity,

        image_path=image_path,

        heatmap_path=heatmap_path,

        treatment=treatment,

        symptoms=symptoms
    )

# =========================================
# RUN APP
# =========================================

if __name__ == '__main__':

    app.run(debug=True)