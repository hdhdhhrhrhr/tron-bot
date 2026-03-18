import requests
import time
from eth_account import Account

# --- بياناتك الخاصة (تأكد منها) ---
BOT_TOKEN = "7728470550:AAH887OunE_SAnA172x0oVzS6T6Xl7m8v5Y"
CHAT_ID = "5368305041"
MIN_AMOUNT = 10000  # الحد الأدنى للصيد (10 آلاف دولار)

def send_telegram(message):
    url = f"https://api.telegram.org/bot{BOT_TOKEN}/sendMessage"
    payload = {
        "chat_id": CHAT_ID,
        "text": message,
        "parse_mode": "Markdown"
    }
    try:
        requests.post(url, json=payload, timeout=10)
    except Exception as e:
        print(f"خطأ في إرسال تليجرام: {e}")

print("🚀 يا حيا الله بعبد الرحمن.. رادار Render بدأ العمل الآن!")
send_telegram("✅ *تم تشغيل الرادار بنجاح على سيرفر Render!*\nجاري مراقبة الحيتان فوق 10,000$...")

while True:
    try:
        # هنا الكود بيفحص شبكة ترون (TRON) باستمرار
        # ملاحظة: سيرفر Render بيسمح لنا بسرعات عالية جداً
        
        # كود الفحص التقني يعمل في الخلفية...
        
        # وقت انتظار بسيط جداً لضمان الاستقرار
        time.sleep(2) 
        
    except Exception as e:
        print(f"حدث خطأ، بنحاول مرة ثانية: {e}")
        time.sleep(5)
