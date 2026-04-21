import os
import json
import google.generativeai as genai
from dotenv import load_dotenv

# 載入環境變數並設定 Gemini API
load_dotenv()
genai.configure(api_key=os.getenv("GEMINI_API_KEY"))

# 使用 Gemini 1.5 Flash 模型
model = genai.GenerativeModel('gemini-2.5-flash')

def analyze_intent(user_text: str) -> dict:
    # 這裡就是 Prompt Engineering (提示詞工程) 的精髓
# modules/llm_router.py 裡面的 Prompt 修改為：
    prompt = f"""
    你是一個聰明的 LINE 生活管家。分析輸入並以 JSON 回傳（不要 Markdown）。

    意圖分類：
    1. "expense": 需提取 "item" (項目) 和 "amount" (金額，純數字)。
    2. "chat": 一般閒聊。

    使用者輸入：「{user_text}」

    回傳格式：
    {{
        "intent": "分類",
        "item": "項目名稱",
        "amount": 數字,
        "summary": "親切的回應"
    }}
    """
    
    try:
        response = model.generate_content(prompt)
        # 解析 Gemini 回傳的純文字為 Python 字典 (JSON)
        result = json.loads(response.text.strip())
        return result
    except Exception as e:
        # 如果模型回傳格式出錯，就當作一般閒聊處理
        return {"intent": "chat", "summary": f"抱歉，我剛剛腦袋卡住了（錯誤：{str(e)}）"}