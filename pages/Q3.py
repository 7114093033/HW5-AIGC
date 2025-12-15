import tempfile
from pathlib import Path

import streamlit as st

from Q3_PPT_Redesign.redesign import redesign


st.set_page_config(page_title="Q3 | HW5-AIGC", layout="wide")


st.title("Q3：PPT 版型重新設計")
st.write("上傳 PPTX，產生兩種風格（Style A 深色扁平 / Style B 淺色極簡），並提供下載。")


uploaded = st.file_uploader("上傳 PPTX", type=["pptx"])

if uploaded is not None:
    with tempfile.TemporaryDirectory() as tmpdir:
        tmpdir = Path(tmpdir)
        src_path = tmpdir / uploaded.name
        src_path.write_bytes(uploaded.read())

        with st.spinner("正在重新套版..."):
            out_a, out_b = redesign(src_path, tmpdir)

        col1, col2 = st.columns(2)
        with col1:
            st.download_button(
                "下載 Style A（深色扁平）",
                data=out_a.read_bytes(),
                file_name=out_a.name,
                mime="application/vnd.openxmlformats-officedocument.presentationml.presentation",
            )
        with col2:
            st.download_button(
                "下載 Style B（淺色極簡）",
                data=out_b.read_bytes(),
                file_name=out_b.name,
                mime="application/vnd.openxmlformats-officedocument.presentationml.presentation",
            )
else:
    st.info("請上傳一個 .pptx 檔案來產生兩種新風格。")

st.caption("提示：兩種風格會調整背景色、字型、字級、字色、段落間距與頁腳文字。")
