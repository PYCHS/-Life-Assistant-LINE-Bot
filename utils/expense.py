from datetime import datetime
from utils.gsheets_client import get_worksheet

def record_expense(item: str, amount: int, note: str = ""):
    ws = get_worksheet("Expense")
    now = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    ws.append_row([now, item, amount, note])
    return f"✅ 已記錄：{item} ${amount}"