from transformers import pipeline

# Load classifier once
classifier = pipeline(
    task="text-classification",
    model="models/intent_model"
)


def predict_intent(text: str):
    """
    Predict user intent.

    Returns
    -------
    (intent, confidence)
    """

    try:

        prediction = classifier(text)[0]

        return (
            prediction["label"],
            round(prediction["score"], 4)
        )

    except Exception as e:

        print(f"Intent Error: {e}")

        return "Unknown", 0.0