"""Inference helpers for AI/Human classifier."""
from __future__ import annotations

import re
import sys
from pathlib import Path
from typing import Dict, List, Tuple

import joblib
import numpy as np

# Support running as a module or as a script.
ROOT = Path(__file__).resolve().parent
if str(ROOT.parent) not in sys.path:
    sys.path.append(str(ROOT.parent))

from Q1_AI_Detector.train import MODEL_PATH  # type: ignore


def load_model():
    if not Path(MODEL_PATH).exists():
        raise FileNotFoundError(f"模型不存在，請先執行訓練：python {MODEL_PATH.parent.name}/train.py")
    return joblib.load(MODEL_PATH)


def _explain(text: str, model) -> Tuple[str, List[Dict[str, float]]]:
    tfidf = model.named_steps["tfidf"]
    clf = model.named_steps["clf"]
    vec = tfidf.transform([text])
    feature_names = tfidf.get_feature_names_out()
    coefs = clf.coef_[0]
    contrib = vec.multiply(coefs).toarray()[0]

    if contrib.size == 0:
        return "未偵測到可用特徵", []

    top_idx = np.argsort(np.abs(contrib))[-6:][::-1]
    top_features = []
    for idx in top_idx:
        if contrib[idx] == 0:
            continue
        top_features.append({"feature": feature_names[idx], "weight": float(contrib[idx])})

    tokens = re.findall(r"\b[\w\u4e00-\u9fff]+\b", text.lower())
    connectors = {"furthermore", "moreover", "therefore", "thus", "in", "conclusion", "however", "hence", "consequently"}
    connector_hits = [t for t in tokens if t in connectors]
    hint_parts = []
    if connector_hits:
        hint_parts.append(f"偵測到模板連接詞：{', '.join(sorted(set(connector_hits)))}")
    repeated_ratio = 1 - (len(set(tokens)) / (len(tokens) or 1))
    if repeated_ratio > 0.35:
        hint_parts.append("詞彙重複率偏高")
    if not hint_parts:
        hint_parts.append("用詞分布正常，未見明顯模板痕跡")
    explanation = "；".join(hint_parts)
    return explanation, top_features


def predict_proba(text: str) -> Tuple[float, float, List[Dict[str, float]]]:
    """Return (ai_pct, human_pct, top_features). Raises if model missing."""
    model = load_model()
    prob = model.predict_proba([text or ""])[0][1]
    ai_pct = float(prob * 100)
    human_pct = float((1 - prob) * 100)
    _, top_features = _explain(text, model)
    return ai_pct, human_pct, top_features


def analyze_text(text: str) -> Tuple[float, float, List[Dict[str, float]], str]:
    """Return (ai_pct, human_pct, top_features, explanation)."""
    model = load_model()
    prob = model.predict_proba([text or ""])[0][1]
    ai_pct = float(prob * 100)
    human_pct = float((1 - prob) * 100)
    explanation, top_features = _explain(text, model)
    return ai_pct, human_pct, top_features, explanation
