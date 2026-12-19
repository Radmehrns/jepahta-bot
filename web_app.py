import os
import threading
from flask import Flask
import asyncio

# ایجاد وب‌سرور سبک برای راضی نگه‌داشتن رندر
app = Flask(__name__)

@app.route('/')
def home():
    return "🤖 JPAHTA Bot is Alive & Running 24/7!"

def run_flask():
    port = int(os.environ.get("PORT", 10000))
    app.run(host="0.0.0.0", port=port)

def start_bot():
    # اجرای حلقه اصلی بات بله در یک ترد جداگانه
    from main import main
    asyncio.run(main())

if __name__ == "__main__":
    # ۱. روشن کردن وب‌سرور در پس‌زمینه
    flask_thread = threading.Thread(target=run_flask)
    flask_thread.daemon = True
    flask_thread.start()

    # ۲. روشن کردن خود بات
    start_bot()
