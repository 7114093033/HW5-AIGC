"""Train TF-IDF + Logistic Regression classifier for AI/Human text."""
from __future__ import annotations

import sys
from pathlib import Path
from typing import Tuple

import joblib
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import accuracy_score
from sklearn.model_selection import train_test_split
from sklearn.pipeline import Pipeline

# Support running as a module or as a script.
ROOT = Path(__file__).resolve().parent
if str(ROOT.parent) not in sys.path:
    sys.path.append(str(ROOT.parent))

try:
    from .data import load_dataset  # type: ignore
except ImportError:
    from Q1_AI_Detector.data import load_dataset  # type: ignore


MODEL_PATH = ROOT / "model.joblib"


def build_model() -> Pipeline:
    """Create the pipeline."""
    return Pipeline(
        [
            ("tfidf", TfidfVectorizer(max_features=4000, ngram_range=(1, 2))),
            ("clf", LogisticRegression(max_iter=2000, n_jobs=-1)),
        ]
    )


def train_and_save(model_path: Path = MODEL_PATH) -> Tuple[Pipeline, float]:
    """Train on the synthetic dataset, persist the model, return (pipeline, val_acc)."""
    texts, labels = load_dataset()
    X_train, X_val, y_train, y_val = train_test_split(
        texts, labels, test_size=0.2, random_state=42, stratify=labels
    )
    pipeline = build_model()
    pipeline.fit(X_train, y_train)
    preds = pipeline.predict(X_val)
    acc = accuracy_score(y_val, preds)

    model_path.parent.mkdir(parents=True, exist_ok=True)
    joblib.dump(pipeline, model_path)
    return pipeline, acc


def main() -> None:
    _, acc = train_and_save()
    print(f"Model trained and saved to: {MODEL_PATH}")
    print(f"Validation accuracy: {acc:.3f}")


if __name__ == "__main__":
    main()
