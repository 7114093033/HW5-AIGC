import json

import requests
import streamlit as st


st.set_page_config(page_title="Q2 | HW5-AIGC", layout="wide")


st.title("Q2：n8n Webhook 測試")
st.write("貼上 n8n Webhook URL，輸入訊息並送出，顯示回應結果。")

webhook_url = st.text_input("Webhook URL（n8n Webhook Production/Test URL）", placeholder="https://your-n8n-endpoint/webhook/ai-demo")
payload_text = st.text_area("要送出的文字", value="hello n8n", height=120)

if st.button("送出到 Webhook"):
    if not webhook_url.strip():
        st.warning("請先填入 Webhook URL")
    else:
        try:
            resp = requests.post(
                webhook_url.strip(),
                json={"message": payload_text},
                timeout=15,
            )
            st.success(f"狀態碼：{resp.status_code}")
            try:
                data = resp.json()
                st.json(data)
            except Exception:
                st.write("回應內容：")
                st.code(resp.text)
        except Exception as e:
            st.error(f"請求失敗：{e}")

st.caption("提示：預設 workflow 會用 Mock AI 回覆，不需 API key；如需真實 LLM，請在 n8n 啟用 HTTP Request 節點並設定 OPENAI_API_KEY。")
