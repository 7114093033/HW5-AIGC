import streamlit as st
from pathlib import Path

from Q1_AI_Detector.predict import analyze_text, load_model
from Q1_AI_Detector.train import MODEL_PATH, train_and_save


st.set_page_config(page_title="Q1 | AI/Human Detector", layout="wide")

st.title("Q1：AI / Human 文章偵測器（最低可交版）")
st.write("使用 TF-IDF + Logistic Regression，輸入文字後顯示 AI% / Human% 以及簡短解釋。")

model_exists = Path(MODEL_PATH).exists()

col_state, col_train = st.columns([2, 1])
with col_state:
    if model_exists:
        st.success(f"模型已就緒：{MODEL_PATH.name}")
    else:
        st.warning("尚未訓練：找不到 model.joblib，請先點擊右側按鈕訓練。")

with col_train:
    if st.button("一鍵訓練模型"):
        with st.spinner("訓練中..."):
            _, acc = train_and_save()
        st.success(f"訓練完成，驗證集 accuracy：{acc:.3f}")
        model_exists = True


sample_text = (
    "In conclusion, the integration of advanced analytics demonstrates a transformative potential across multiple verticals."
)
text = st.text_area("輸入待分析的文字（可多行）", value=sample_text, height=180)

if st.button("Analyze"):
    if not model_exists:
        st.error("尚未訓練模型，請先執行上方「一鍵訓練模型」。")
    elif not text.strip():
        st.warning("請輸入文字再分析。")
    else:
        try:
            ai_pct, human_pct, top_features, explanation = analyze_text(text)
            c1, c2 = st.columns(2)
            c1.metric("AI 機率", f"{ai_pct:.1f}%")
            c2.metric("Human 機率", f"{human_pct:.1f}%")
            st.write("解釋：", explanation)

            if top_features:
                st.write("Top features（正值越偏 AI、負值越偏 Human）：")
                st.table(top_features)
            else:
                st.info("未偵測到顯著特徵。")
        except FileNotFoundError as e:
            st.error(str(e))
        except Exception as e:
            st.error(f"推論時發生錯誤：{e}")

st.caption("若需重新訓練，可刪除 model.joblib 或直接再點一次「一鍵訓練模型」。")
