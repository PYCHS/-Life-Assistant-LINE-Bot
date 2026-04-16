# 🤖 Life Assistant LINE Bot

> 一個專為忙碌的大學生與開發者打造，結合 LLM (Large Language Model) 與多項外部 API 的全能生活管家 LINE Bot。透過自然語言輸入，自動解析意圖並處理日常記帳、行程規劃、情侶約會排程、訓練紀錄與知識管理，將生活中的認知負擔降到最低。

![Python](https://img.shields.io/badge/Python-3.10+-blue)
![FastAPI](https://img.shields.io/badge/FastAPI-0.100+-green)
![Gemini API](https://img.shields.io/badge/LLM-Gemini%201.5%20Flash-orange)
![Google APIs](https://img.shields.io/badge/Integration-Google%20Calendar%20%7C%20Sheets-red)
![License](https://img.shields.io/badge/License-MIT-lightgrey)

## ✨ 核心功能 (Features)

本專案實作了「LLM 意圖路由器 (Intent Router)」，不需記憶繁瑣的斜線指令，只需傳送自然語言，系統會自動分流至對應模組處理：

- **💖 智慧約會管家 (Smart Date Scheduler & Planner)**
  - 串接雙人 Google Calendar。
  - 輸入：「這週末幫我和女友排個半天的台南約會」
  - 動作：自動使用 `freebusy` API 比對雙方空檔（例如自動避開 4/1 10:00-13:00 的 HP 面試），並透過 Gemini 結合 Google Places API 生成專屬行程規劃。
- **💰 智慧記帳 (Expense Tracker)**
  - 輸入：「今天午餐在育樂街吃健康餐盒 120 元」
  - 動作：自動分類（餐飲）並寫入 Google Sheets，方便月底檢視財務目標。
- **📅 行程與死線萃取 (Calendar & Deadline Sync)**
  - 輸入：「記一下 TASA 暑期實習申請的截止日期是下週五下午 5 點」
  - 動作：萃取時間與事件，自動加入個人的 Google Calendar 並設定提醒。
- **🏋️ 訓練與疲勞速記 (Workout & Recovery Logger)**
  - 輸入：「今天校隊練球 3 小時，重訓做划船 50kg 4組8下」
  - 動作：記錄至試算表，追蹤每週訓練容量 (Volume) 與漸進式超負荷進度。
- **📝 論文/技術文章摘要 (Paper Summarizer)**
  - 輸入：`[arXiv 連結]` 或技術文章網址
  - 動作：自動爬取內文、生成繁中重點懶人包，並存入待讀清單。
- **📦 保養品庫存追蹤 (Inventory Tracker)**
  - 輸入：「今天開了一罐新的 Torriden 精華液」
  - 動作：記錄開封日，並於預估耗盡前推播提醒補貨。

## 🛠️ 技術棧 (Tech Stack)

- **後端框架：** Python 3 / FastAPI
- **自然語言處理 (NLP)：** Google Gemini 1.5 Flash API
- **通訊介面：** LINE Messaging API
- **資料庫/儲存：** Google Sheets API, Supabase (OAuth Token 儲存)
- **外部整合：** Google Calendar API (OAuth 2.0), Google Places API
- **部署環境：** Vercel (Serverless Functions)

## 📂 系統架構 (Project Structure)

```text
my-life-assistant-bot/
├── main.py                 # FastAPI 進入點，負責接收 LINE Webhook
├── requirements.txt        # 依賴套件清單
├── .env.example            # 環境變數範本 (請勿上傳 .env)
├── .gitignore              # Git 忽略清單
├── README.md               # 專案說明文件
├── utils/                  # 共用工具與 API 客戶端
│   ├── line_client.py      # LINE Bot 發送與接收邏輯
│   ├── gsheets_client.py   # Google Sheets 連線邏輯
│   └── auth_helper.py      # Google Calendar OAuth 2.0 授權處理
└── modules/                # 核心業務邏輯
    ├── llm_router.py       # Gemini 大腦：解析意圖並分流
    ├── expense.py          # 記帳邏輯
    ├── calendar_sync.py    # 單人行事曆與死線同步
    ├── itinerary_planner.py # 雙人空檔比對與約會行程生成
    ├── workout.py          # 訓練紀錄邏輯
    └── paper_summary.py    # 論文爬蟲與摘要
