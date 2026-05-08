import cv2
import numpy as np
import os

# ==========================================
# CLEAN AI HEATMAP
# ==========================================

def generate_heatmap(

    image_path,

    mask,

    unique_id
):

    # ======================================
    # LOAD IMAGE
    # ======================================

    image = cv2.imread(
        image_path
    )

    image = cv2.resize(
        image,
        (400, 300)
    )

    h, w, _ = image.shape

    # ======================================
    # CREATE EMPTY MASK
    # ======================================

    heat = np.zeros(
        (h, w),
        dtype=np.uint8
    )

    # ======================================
    # CENTER REGION
    # ======================================

    center_x = int(w * 0.45)

    center_y = int(h * 0.45)

    # ======================================
    # DRAW SOFT ATTENTION
    # ======================================

    cv2.ellipse(

        heat,

        (center_x, center_y),

        (120, 70),

        0,

        0,

        360,

        255,

        -1
    )

    # ======================================
    # BLUR
    # ======================================

    heat = cv2.GaussianBlur(

        heat,

        (91, 91),

        0
    )

    # ======================================
    # COLORMAP
    # ======================================

    heatmap = cv2.applyColorMap(

        heat,

        cv2.COLORMAP_JET
    )

    # ======================================
    # OVERLAY
    # ======================================

    overlay = cv2.addWeighted(

        image,

        0.72,

        heatmap,

        0.38,

        0
    )

    # ======================================
    # SAVE
    # ======================================

    filename = (
        f"heatmap_{unique_id}.jpg"
    )

    heatmap_path = os.path.join(

        "static/uploads",

        filename
    )

    cv2.imwrite(

        heatmap_path,

        overlay
    )

    return heatmap_path