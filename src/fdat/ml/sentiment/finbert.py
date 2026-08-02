from transformers import pipeline


class FinbertClassifier:

    def __init__(self):
        self.classifier = pipeline(
            "text-classification",
            model="ProsusAI/finbert"
        )

    def calculate_sentiment(self,
                            headline: str,
                            summary: str) -> float:

        text = f"{headline}. {summary}".strip()

        results = self.classifier(text, top_k=None)

        probabilities = {
            result["label"].lower(): result["score"]
            for result in results
        }

        positive = probabilities.get("positive", 0.0)
        negative = probabilities.get("negative", 0.0)

        return positive - negative
