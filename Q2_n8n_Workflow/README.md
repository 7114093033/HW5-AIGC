# Q2_n8n_Workflow

Webhook → Function (整理輸入 + Mock 摘要/翻譯) → Respond to Webhook 的最小可交版。可直接匯入 n8n，無需 API key 也能跑。

## 匯入流程
1) 在 n8n 主畫面點右上角 **Import**，選擇 `workflow.json`。  
2) 匯入後會看到節點：Webhook → Function (Mock Summary/Translation) → Respond to Webhook。  
3) 開啟 Webhook 節點，複製 **Production URL**（或 Test URL）。

## 測試方式
使用 curl（POST JSON，欄位 `text` 或 `message` 皆可）：
```bash
curl -X POST "<你的 Webhook URL>" \
  -H "Content-Type: application/json" \
  -d '{"text": "Today we announced a new feature and users liked it."}'
```
預期回傳：
```json
{
  "summary": "Summary: Today we announced a new feature and users liked it....",
  "translation": "翻譯: Today we announced a new feature and users liked it... (mock zh-TW)",
  "length": 62
}
```

## 內容說明
- **Webhook**：接收 POST，讀取 body.text / body.message。  
- **Function (Mock Summary/Translation)**：整理輸入並產生 mock 摘要與翻譯（不需外部 LLM）。  
- **Respond to Webhook**：回傳上一節點的 JSON。

## 如需接 LLM
- 可將 Function 改為 HTTP Request 節點，呼叫你的模型 API，並在 Respond 節點回傳其結果。  
- 若使用 OpenAI，建議以環境變數 `OPENAI_API_KEY` 在 header 帶入 `Authorization: Bearer {{$env.OPENAI_API_KEY}}`。  
- 無 key 時維持預設的 Function（mock）即可正常 demo。

## Streamlit 測試
- `pages/2_Q2_n8n_Workflow.py`：可貼入 Webhook URL + 文字並送出；若 URL 為空，前端直接做 mock 摘要/翻譯，方便離線展示。
