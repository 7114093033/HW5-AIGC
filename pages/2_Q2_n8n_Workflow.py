import json
import textwrap

import requests
import streamlit as st


st.set_page_config(page_title="Q2 | n8n Webhook Demo", layout="wide")

st.title("Q2：n8n Webhook（摘要/翻譯）")
st.write("輸入文字與 Webhook URL，按下按鈕送出。若未填 URL，改用前端 mock 回覆。")

webhook_url = st.text_input("Webhook URL（n8n Webhook Production/Test URL，可留空使用 mock）")
text = st.text_area("輸入文字", value="Today we announced a new feature and users liked it.", height=140)

if st.button("Send / Analyze"):
    if webhook_url.strip():
        try:
            resp = requests.post(
                webhook_url.strip(),
                json={"text": text},
                timeout=15,
            )
            st.success(f"Webhook 狀態碼：{resp.status_code}")
            try:
                st.json(resp.json())
            except Exception:
                st.write("回應內容：")
                st.code(resp.text)
        except Exception as e:
            st.error(f"Webhook 呼叫失敗：{e}")
    else:
        # Mock 回覆（本地）
        summary = f"Summary: {textwrap.shorten(text, width=80, placeholder='...')}"
        translation = f"翻譯: {textwrap.shorten(text, width=50, placeholder='...')} (mock zh-TW)"
        st.info("未填 URL，使用前端 mock。")
        st.json({"summary": summary, "translation": translation, "length": len(text)})

st.caption("提示：未填 URL 時可離線展示；若已部署 n8n，請將 Webhook URL 貼上即可實測。")
