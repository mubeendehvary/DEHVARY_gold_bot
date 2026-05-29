import requests
import os

TOKEN = os.environ.get("BOT_TOKEN")
CHANNEL = "@TALA_ABRAHIM"

def get_gold_price():
    try:
        r = requests.get("https://call.tgju.org/ajax.json", timeout=10)
        data = r.json()
        gold18 = data["current"]["geram18"]["p"]
        gold24 = data["current"]["geram24"]["p"]
        coin = data["current"]["sekee"]["p"]
        dollar = data["current"]["price_dollar_rl"]["p"]
        return gold18, gold24, coin, dollar
    except:
        return None, None, None, None

def send_message(text):
    url = f"https://api.telegram.org/bot{TOKEN}/sendMessage"
    requests.post(url, data={"chat_id": CHANNEL, "text": text, "parse_mode": "HTML"})

def main():
    gold18, gold24, coin, dollar = get_gold_price()
    if not gold18:
        return
    text = f"""💎 <b>نرخ لحظه‌ای طلا</b>

🔸 طلای ۱۸ عیار: {gold18} ریال
🔸 طلای ۲۴ عیار: {gold24} ریال
🪙 سکه تمام: {coin} ریال
💵 دلار: {dollar} ریال

<b>طلاسازی و طلافروشی حاجی ابراهیم دهواری</b>
📱 09384227380
🆔 @TALA_ABRAHIM
🔗 https://t.me/tala_haji_abrahim"""
    send_message(text)

if __name__ == "__main__":
    main()
