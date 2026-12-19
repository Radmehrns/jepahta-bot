import os
import threading
import asyncio
from flask import Flask
from bale_handler import BaleHandler
from config import Config

app = Flask(__name__)

@app.route('/')
def home():
    return "JPAHTA Bot is alive and running on Bale! 🚀"

def run_bale_bot():
    """اجرای حلقه پولینگ بات بله در یک ترد جداگانه"""
    try:
        print("🤖 Starting Bale Bot polling...")
        handler = BaleHandler()
        asyncio.run(handler.start_polling())
    except Exception as e:
        print(f"❌ Error in Bale Bot polling: {e}")

if __name__ == '__main__':
    # ۱. اجرای بات بله در بک‌گراند (یک ترد جداگانه)
    bot_thread = threading.Thread(target=run_bale_bot, daemon=True)
    bot_thread.start()

    # ۲. اجرای وب‌سرور Flask برای پاسخ به پورت رندر (الزامی برای Web Service رایگان)
    port = int(os.environ.get("PORT", 10000))
    app.run(host="0.0.0.0", port=port)

