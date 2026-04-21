import os
from fastapi import FastAPI, Request, HTTPException
from dotenv import load_dotenv
from linebot.v3 import WebhookHandler
from linebot.v3.exceptions import InvalidSignatureError
from linebot.v3.messaging import Configuration, ApiClient, MessagingApi, ReplyMessageRequest, TextMessage
from linebot.v3.webhooks import MessageEvent, TextMessageContent

from modules.expense import record_expense
from modules.llm_router import analyze_intent

# 載入 .env 檔案中的環境變數
load_dotenv()

app = FastAPI()

# 設定 LINE Bot 的金鑰
CHANNEL_SECRET = os.getenv("LINE_CHANNEL_SECRET")
CHANNEL_ACCESS_TOKEN = os.getenv("LINE_CHANNEL_ACCESS_TOKEN")

configuration = Configuration(access_token=CHANNEL_ACCESS_TOKEN)
handler = WebhookHandler(CHANNEL_SECRET)

# 這是 LINE 伺服器會打過來的 Endpoint (Webhook URL)
@app.post("/callback")
async def callback(request: Request):
    # 取得 LINE 附加在 Header 中的數位簽章
    signature = request.headers.get("X-Line-Signature", "")
    
    # 取得請求的 body
    body = await request.body()
    body_str = body.decode("utf-8")
    
    # 驗證簽章是否真的是 LINE 官方送來的，防止偽造請求
    try:
        handler.handle(body_str, signature)
    except InvalidSignatureError:
        raise HTTPException(status_code=400, detail="Invalid signature")
    return "OK"

@handler.add(MessageEvent, message=TextMessageContent)
def handle_message(event):
    with ApiClient(configuration) as api_client:
        line_bot_api = MessagingApi(api_client)
        
        user_message = event.message.text
        analysis_result = analyze_intent(user_message)
        
        intent = analysis_result.get("intent", "chat")
        summary = analysis_result.get("summary", "收到你的訊息了！")
        
        # 💡 修改這裡的邏輯：
        if intent == "expense":
            # 把 LLM 抓出來的項目和金額拿出來
            item = analysis_result.get("item", "未知名稱")
            amount = analysis_result.get("amount", 0)
            
            try:
                # 真正呼叫寫入 Google Sheets 的動作！
                sheet_msg = record_expense(item, amount)
                reply_text = f"💰 【記帳模式觸發】\n{summary}\n{sheet_msg}"
            except Exception as e:
                # 如果權限或 ID 設定錯了，機器人會把錯誤訊息回傳給你
                reply_text = f"💰 【記帳模式觸發】\n{summary}\n⚠️ 寫入失敗錯誤碼：{str(e)}"
                
        elif intent == "workout":
            reply_text = f"🏋️ 【訓練紀錄觸發】\n{summary}"
        else:
            reply_text = f"🤖 【閒聊模式】\n{summary}"
        
        line_bot_api.reply_message(
            ReplyMessageRequest(
                reply_token=event.reply_token,
                messages=[TextMessage(text=reply_text)]
            )
        )
