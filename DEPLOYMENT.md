# 🚀 راهنمای گام‌به‌گام Deployment

## ✅ کد آماده است!

---

## 📋 مرحله ۱: نصب محلی

### ۱.۱ نصب Python
```bash
python --version
# باید 3.9+ باشد
```

### ۱.۲ نصب وابستگی‌ها
```bash
cd jpahta-bot-final
pip install -r requirements.txt
```

### ۱.۳ اضافه کردن PDF ها
```bash
# کتاب‌های فیزیک را در اینجا قرار دهید:
knowledge_base/pdfs/
```

### ۱.۴ تست محلی
```bash
python main.py
```

---

## 🌐 مرحله ۲: Deployment در Render.com

### ۲.۱ ساخت حساب GitHub
1. برو به https://github.com
2. ثبت‌نام کن
3. یک repository جدید بساز (مثلاً `jpahta-bot`)

### ۲.۲ آپلود کد به GitHub
```bash
cd jpahta-bot-final
git init
git add .
git commit -m "Initial commit"
git remote add origin https://github.com/YOUR_USERNAME/jpahta-bot.git
git push -u origin main
```

### ۲.۳ ثبت‌نام در Render
1. برو https://render.com
2. "Sign Up" با GitHub
3. اجازه دسترسی بده

### ۲.۴ ایجاد Web Service
1. داخل Dashboard
2. دکمه **"New"** → **"Web Service"**
3. انتخاب repository تو (`jpahta-bot`)
4. تنظیمات:
   - **Name:** jpahta-bot
   - **Runtime:** Python 3
   - **Build Command:** `pip install -r requirements.txt`
   - **Start Command:** `python main.py`
   - **Instance Type:** Free

### ۲.۵ تنظیم Environment Variables
در بخش **Environment** این‌ها را اضافه کن:

```
BALE_TOKEN = your_bale_token_here
GROQ_API_KEY = your_groq_key_here
GROQ_MODEL = mixtral-8x7b-32768
```

### ۲.۶ Deploy
دکمه **"Create Web Service"** بزن!

---

## ✅ تمام!

بات الان 24/7 روی Render اجرا می‌شود!

---

## 🧪 تست بات در Bale

1. برو Bale
2. جستجوی بات (با username که ساختی)
3. `/start` بزن
4. سوال بپرس!

---

## 📝 نکات مهم

⚠️ **PDF ها:**
- فعلاً بدون PDF هم کار می‌کند
- برای اضافه کردن PDF، باید آنها را در repository قرار دهی
- یا از Render Disk استفاده کنی (پولی است)

⚠️ **Free Tier Render:**
- بعد از 15 دقیقه بی‌فعالیت sleep می‌شود
- اولین پیام 30 ثانیه طول می‌کشد
- برای همیشه active: Upgrade به پولی

---

## 🆘 مشکل؟

اگر خطا دیدی، در Render:
- رو **Logs** کلیک کن
- خطاها را بخوان
- به من بگو!
