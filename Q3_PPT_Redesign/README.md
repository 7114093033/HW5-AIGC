# Q3_PPT_Redesign

以 `python-pptx` 重新套版並輸出兩種風格：
- Style A：深色扁平（深底、亮色字）
- Style B：淺色極簡（淺底、深色字）

## 安裝依賴
```bash
pip install -r ../requirements.txt
```

## 本機測試
```bash
python Q3_PPT_Redesign/redesign.py path/to/input.pptx --outdir out/
```
會在 `out/` 產生：
- `styleA.pptx`
- `styleB.pptx`

## Streamlit 整合
- `pages/3_Q3_PPT_Redesign.py`：上傳 PPTX 後會呼叫 `redesign()` 產生 Style A / Style B，並提供下載按鈕。***
