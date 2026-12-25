import os

import joblib
import pandas as pd
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import classification_report
from sklearn.pipeline import make_pipeline

HERE = os.path.dirname(os.path.abspath(__file__))

LABELS = {"joy": "Happy", "love": "Happy",
          "sadness": "Disappointed", "fear": "Stressed"}

GO_LABELS = {"neutral": "Neutral", "disappointment": "Disappointed",
             "nervousness": "Stressed"}


def load_kaggle(name):
    data = pd.read_csv(os.path.join(HERE, name), sep=";",
                       names=["text", "label"])
    data["label"] = data["label"].map(LABELS)
    return data.dropna()


def load_goemotions(name, limit=2000):
    data = pd.read_csv(os.path.join(HERE, name))
    parts = []
    for column, label in GO_LABELS.items():
        rows = data[data[column] == 1][["text"]].drop_duplicates()
        rows = rows.sample(min(limit, len(rows)), random_state=42)
        parts.append(rows.assign(label=label))
    return pd.concat(parts)


own = pd.read_csv(os.path.join(HERE, "data.csv"))[["text", "label"]]
frames = [load_kaggle("train.txt"), own]

if os.path.exists(os.path.join(HERE, "goemotions.csv")):
    frames.append(load_goemotions("goemotions.csv"))

train = pd.concat(frames)
test = load_kaggle("test.txt")

model = make_pipeline(
    TfidfVectorizer(ngram_range=(1, 2), min_df=2),
    LogisticRegression(C=5, max_iter=2000, class_weight="balanced"),
)

model.fit(train["text"], train["label"])
print(classification_report(test["label"], model.predict(test["text"]),
                            zero_division=0))

joblib.dump(model, os.path.join(HERE, "model.joblib"))
print("Model saved")