import os
import google.generativeai as genai
from dotenv import load_dotenv

# 載入 .env 裡面的 API Key
load_dotenv()
genai.configure(api_key=os.getenv("GEMINI_API_KEY"))

print("🔍 正在向 Google 查詢可用的模型清單...\n")

# 呼叫 list_models() 並過濾出支援生成文字 (generateContent) 的模型
for m in genai.list_models():
    if 'generateContent' in m.supported_generation_methods:
        print(f"模型名稱: {m.name}")