# =========================
# MULTI-MODAL FUSION ENGINE
# =========================

def fuse_predictions(

    image_confidence,

    symptom_confidence,

    metadata_score=0.5
):

    final_score = (

        0.5 * image_confidence +

        0.3 * symptom_confidence +

        0.2 * metadata_score
    )

    return round(
        final_score * 100,
        2
    )