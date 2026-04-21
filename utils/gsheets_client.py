import os
import gspread
from oauth2client.service_account import ServiceAccountCredentials
from dotenv import load_dotenv

load_dotenv()

# 設定授權範圍
SCOPE = ["https://spreadsheets.google.com/feeds", "https://www.googleapis.com/auth/drive"]
# 指向你剛剛下載的 JSON 檔案
CREDS_FILE = "service-account.json"

def get_worksheet(sheet_name: str):
    creds = ServiceAccountCredentials.from_json_keyfile_name(CREDS_FILE, SCOPE)
    client = gspread.authorize(creds)
    spreadsheet_id = os.getenv("SPREADSHEET_ID")
    
    # 開啟試算表，若工作表不存在就建立一個
    spreadsheet = client.open_by_key(spreadsheet_id)
    try:
        return spreadsheet.worksheet(sheet_name)
    except gspread.exceptions.WorksheetNotFound:
        # 初始標題列
        if sheet_name == "Expense":
            ws = spreadsheet.add_worksheet(title=sheet_name, rows="100", cols="20")
            ws.append_row(["時間", "項目", "金額", "備註"])
            return ws
        return spreadsheet.add_worksheet(title=sheet_name, rows="100", cols="20")
    