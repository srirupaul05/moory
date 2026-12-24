POSITIVE = {"good", "great", "happy", "love", "awesome", "nice", "fun"}
NEGATIVE = {"bad", "sad", "angry", "hate", "terrible", "boring", "tired"}


def analyze(text):
    words = [word.strip(".,!?") for word in text.lower().split()]
    score = sum(w in POSITIVE for w in words) - sum(w in NEGATIVE for w in words)

    if score > 0:
        return "Positive"
    if score < 0:
        return "Negative"
    return "Neutral"