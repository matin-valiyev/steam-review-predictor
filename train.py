import json
import joblib
import pandas as pd
import yaml
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import accuracy_score, classification_report, f1_score
from sklearn.model_selection import train_test_split

with open("config.yaml", "r", encoding="utf-8") as f:
    cfg = yaml.safe_load(f)

df = pd.read_csv(cfg["data"]["dataset_path"])
X_text = df["review_text"]
y = df["recommended"]

X_train_text, X_test_text, y_train, y_test = train_test_split(
    X_text,
    y,
    test_size=cfg["data"]["test_size"],
    random_state=cfg["random_seed"],
    stratify=y,
)

vectorizer = TfidfVectorizer(
    max_features=cfg["model"]["max_features"],
    ngram_range=tuple(cfg["model"]["ngram_range"]),
)
X_train = vectorizer.fit_transform(X_train_text)
X_test = vectorizer.transform(X_test_text)

model = LogisticRegression(C=cfg["model"]["C"], random_state=cfg["random_seed"])
model.fit(X_train, y_train)

preds = model.predict(X_test)
acc = accuracy_score(y_test, preds)
f1 = f1_score(y_test, preds)

metrics = {
    "accuracy": round(float(acc), 4),
    "f1_score": round(float(f1), 4),
    "test_samples": int(len(y_test)),
}

with open(cfg["output"]["metrics_path"], "w", encoding="utf-8") as f:
    json.dump(metrics, f, indent=2)

joblib.dump({"vectorizer": vectorizer, "model": model}, cfg["output"]["model_path"])

print(f"Accuracy: {metrics['accuracy']} | F1: {metrics['f1_score']}")
print(classification_report(y_test, preds))