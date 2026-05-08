def generate_explanation(

    model,

    features,

    feature_dict
):

    explanation = {

        "Area":

        round(
            float(
                feature_dict.get(
                    "Area",
                    0
                )
            ),
            2
        ),

        "Perimeter":

        round(
            float(
                feature_dict.get(
                    "Perimeter",
                    0
                )
            ),
            2
        ),

        "Mean Intensity":

        round(
            float(
                feature_dict.get(
                    "Mean Intensity",
                    0
                )
            ),
            2
        ),

        "Std Intensity":

        round(
            float(
                feature_dict.get(
                    "Std Intensity",
                    0
                )
            ),
            2
        ),

        "Max Intensity":

        round(
            float(
                feature_dict.get(
                    "Max Intensity",
                    0
                )
            ),
            2
        ),

        "Min Intensity":

        round(
            float(
                feature_dict.get(
                    "Min Intensity",
                    0
                )
            ),
            2
        )
    }

    return explanation