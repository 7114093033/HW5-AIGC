# HW5-AIGC Streamlit App

一個可部署到 Streamlit Cloud 的多頁面示範，包含 Q1/Q2/Q3 三個頁面（目前為 placeholder，可自行擴充）。

## 需求
- Python 3.9+（建議使用虛擬環境）
- 依照 `requirements.txt` 安裝套件

## 本機執行
1) 建立並啟用虛擬環境（Windows PowerShell 範例）  
   ```powershell
   python -m venv .venv
   .\.venv\Scripts\activate
   ```
2) 安裝依賴  
   ```powershell
   pip install -r requirements.txt
   ```
3) 啟動開發伺服器  
   ```powershell
   streamlit run app.py
   ```
4) 瀏覽器開啟後，從左側選單切換 Q1/Q2/Q3。

## 部署到 Streamlit Cloud
1) 將此專案推到 GitHub（或可存取的 Git 遠端）。  
2) 登入 [Streamlit Community Cloud](https://streamlit.io/cloud) 並點選「New app」。  
3) 選擇對應的 repository/branch，`Main file path` 填入 `app.py`。  
4) （可選）於「Advanced settings」填入 `secrets.toml` 內容。  
5) Deploy 後即可在雲端瀏覽，同樣能透過側邊欄切換 Q1/Q2/Q3。

## 專案結構
- `app.py`：主入口，設定頁面並導向多頁面導航。
- `pages/`：Streamlit 多頁目錄，內含 `Q1.py`、`Q2.py`、`Q3.py` placeholder。
- `requirements.txt`：Python 依賴。
- `.gitignore`：版本控制忽略設定。
- `logs/chat_log.md`：需求與實作摘要紀錄，後續更新請持續 append。

## 記錄習慣
- 每完成一個大功能，將「需求摘要 + 執行內容」以條列附加在 `logs/chat_log.md`。*** End Patch​்json to=functions.apply_patch ***!
