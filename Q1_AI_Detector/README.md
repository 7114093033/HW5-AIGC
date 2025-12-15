# Q1_AI_Detector

AI / Human 文章偵測器（TF-IDF + Logistic Regression，無需 API key）。

## 檔案
- `data.py`：產生小型合成資料集（預設 120 筆 AI + 120 筆 Human）。
- `train.py`：訓練並輸出 `model.joblib`（含 vectorizer + model），會列印 validation accuracy。
- `predict.py`：載入模型並提供 `predict_proba(text)->(ai_pct, human_pct, top_features, explanation)`，若模型不存在會丟 FileNotFoundError。
- `model.joblib`：訓練後產生。

## 安裝依賴
```bash
pip install -r ../requirements.txt
```

## 訓練
```bash
python Q1_AI_Detector/train.py
```
會在同資料夾產生 `model.joblib`，並印出 validation accuracy。

## 推論（程式呼叫）
```python
from Q1_AI_Detector.predict import predict_proba

ai_pct, human_pct, top_features, explanation = predict_proba("This is a sample paragraph.")
print(ai_pct, human_pct, top_features, explanation)
```

## Streamlit 頁面
`pages/1_Q1_AI_Detector.py`：
- 若模型不存在，會提示「尚未訓練」並提供「一鍵訓練」按鈕（等同執行 train.py）。
- 提供文字輸入框與 Analyze 按鈕，顯示 AI% / Human% 及簡短解釋與 top features。
