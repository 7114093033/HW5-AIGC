# HW5-AIGC Report

## Q1：AI / Human 文章偵測器
- 目的：區分輸入文字更偏 AI 生成或人類撰寫，提供百分比並附簡短解釋。
- 方法：小型示例資料（AI 風格 vs 人類口語），使用 TF-IDF + Logistic Regression。
- 如何執行：`streamlit run app.py` → Q1 頁面輸入文字即可；或 `python Q1_AI_Detector/train.py` 重新訓練、`predict.py` 提供推論 API。
- Demo 連結：`<placeholder>`
- GitHub 連結：`<placeholder>`
- 相關檔案：`app.py`、`pages/Q1.py`、`Q1_AI_Detector/data.py`、`Q1_AI_Detector/train.py`、`Q1_AI_Detector/predict.py`、`Q1_AI_Detector/README.md`

## Q2：n8n 自動化流程（Webhook → AI 回覆）
- 目的：提供可匯入 n8n 的 AI 回覆 webhook 範例，並在 Streamlit 中可貼 URL 測試。
- 方法：n8n workflow 包含 Webhook → Set Prompt → Mock AI（無 key 可跑）/HTTP Request (LLM) → Respond to Webhook。
- 如何執行：n8n 匯入 `Q2_n8n_Workflow/workflow.json`，取得 Webhook URL；在 Streamlit Q2 頁面貼 URL 並 POST 測試。若要真實 LLM，啟用 HTTP 節點並設 `OPENAI_API_KEY`。
- Demo 連結：`<placeholder>`
- GitHub 連結：`<placeholder>`
- 相關檔案：`pages/Q2.py`、`Q2_n8n_Workflow/workflow.json`、`Q2_n8n_Workflow/README.md`

## Q3：PPT 版型重新設計（兩種風格）
- 目的：將上傳的 PPTX 重新套版，輸出兩種可辨識的風格。
- 方法：使用 python-pptx 讀取並套用 Style A（深色扁平）、Style B（淺色極簡），調整背景、字型/字級、字色、段落間距與頁腳。
- 如何執行：`streamlit run app.py` → Q3 頁面上傳 PPTX、下載兩個新檔；或 `python Q3_PPT_Redesign/redesign.py your.pptx --outdir out/`。
- Demo 連結：`<placeholder>`
- GitHub 連結：`<placeholder>`
- 相關檔案：`pages/Q3.py`、`Q3_PPT_Redesign/redesign.py`、`Q3_PPT_Redesign/README.md`

## 附錄：AI Agent 對話紀錄（節錄自 logs/chat_log.md）
```
- 初始設定：需求為建立可部署到 Streamlit Cloud 的多頁 Streamlit 專案，包含 app.py、Q1/Q2/Q3 placeholder 頁面、requirements.txt、.gitignore、README（含本機/部署說明），並開始使用 chat_log.md 紀錄。執行內容：新增多頁結構（app.py + pages/Q1.py、Q2.py、Q3.py）、加入基礎需求與忽略檔案、撰寫 README 指南、建立本紀錄檔並寫入首次摘要。
- Q1：AI/Human 文章偵測器。需求：Streamlit Q1 頁面輸入文字、給出 AI%/Human%，方法 TF-IDF+LogisticRegression，封裝 data/train/predict，提供小型示例資料集與 README，無需 API key。執行內容：新增 Q1_AI_Detector 下 data.py(train dataset)、train.py(訓練並存 model.joblib)、predict.py(載入/推論+解釋)、README.md；更新 pages/Q1.py 導入推論、顯示百分比與簡短解釋；requirements 增加 scikit-learn。
- Q2：n8n 自動化流程（Webhook → Set → Mock AI/HTTP → Respond）。需求：提供可匯入的 workflow.json、README 教學（匯入、憑證、測試、無 key 替代），Streamlit Q2 頁面可貼 Webhook URL 並 POST 顯示結果。執行內容：新增 Q2_n8n_Workflow/workflow.json（預設 Mock AI，可啟用 HTTP Request 節點用 OPENAI_API_KEY）、README 說明匯入與測試、更新 pages/Q2.py 以 requests.post 送出並呈現回應、requirements 加入 requests。
- Q3：PPT 版型重新設計（兩種風格輸出）。需求：用 python-pptx 讀入 PPTX，產生 Style A 深色扁平與 Style B 淺色極簡，Streamlit Q3 支援上傳並下載兩個新檔，並撰寫 README。執行內容：新增 Q3_PPT_Redesign/redesign.py（兩種 style 佈景與頁腳）、README.md（使用/測試說明）、更新 pages/Q3.py 支援上傳->重新套版->下載、requirements 加入 python-pptx。
```
