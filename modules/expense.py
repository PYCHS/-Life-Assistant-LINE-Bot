from datetime import datetime
from utils.gsheets_client import get_worksheet

def record_expense(item: str, amount: int, note: str = ""):
    # 取得名為 "Expense" 的工作表 (如果沒有，它會自動建立)
    ws = get_worksheet("Expense")
    
    # 取得現在的時間，格式化為 年-月-日 時:分:秒
    now = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    
    # 將時間、項目、金額、備註寫入試算表的新的一行
    ws.append_row([now, item, amount, note])
    
    return f"✅ 已記錄：{item} ${amount}"