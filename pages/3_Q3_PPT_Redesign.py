import tempfile
from pathlib import Path

import streamlit as st

from Q3_PPT_Redesign.redesign import redesign


st.set_page_config(page_title="Q3 | PPT Redesign", layout="wide")

st.title("Q3：PPT 版型重新設計（Style A 深色 / Style B 淺色）")
st.write("上傳 PPTX，系統會產生兩個新版：styleA.pptx（深色扁平）、styleB.pptx（淺色極簡）。")

uploaded = st.file_uploader("上傳 PPTX 檔案", type=["pptx"])

if uploaded:
    with tempfile.TemporaryDirectory() as tmpdir:
        tmpdir = Path(tmpdir)
        src = tmpdir / uploaded.name
        src.write_bytes(uploaded.read())

        with st.spinner("重新套版中..."):
            out_a, out_b = redesign(src, tmpdir)

        col1, col2 = st.columns(2)
        with col1:
            st.download_button(
                "下載 Style A（深色扁平）",
                data=out_a.read_bytes(),
                file_name="styleA.pptx",
                mime="application/vnd.openxmlformats-officedocument.presentationml.presentation",
            )
        with col2:
            st.download_button(
                "下載 Style B（淺色極簡）",
                data=out_b.read_bytes(),
                file_name="styleB.pptx",
                mime="application/vnd.openxmlformats-officedocument.presentationml.presentation",
            )
else:
    st.info("請先上傳 .pptx 檔案。")

st.caption("兩種風格已調整背景、字型/字級/顏色與頁腳文字，肉眼可辨。")
