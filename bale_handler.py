"""
Bale Handler - مدیریت بات Bale
"""
import asyncio
import aiohttp
from config import Config
from message_processor import MessageProcessor


class BaleHandler:
    """مدیریت Bale Bot"""
    
    def __init__(self):
        self.token = Config.BALE_TOKEN
        self.api_url = Config.BALE_API_URL.format(token=self.token, method="{method}")
        self.processor = MessageProcessor()
        self.offset = 0
        print("✅ Bale Handler آماده")
    
    async def send_message(self, chat_id: int, text: str):
        """ارسال پیام به کاربر"""
        url = self.api_url.format(method="sendMessage")
        data = {
            "chat_id": chat_id,
            "text": text
        }
        
        async with aiohttp.ClientSession() as session:
            try:
                async with session.post(url, json=data) as response:
                    return await response.json()
            except Exception as e:
                print(f"❌ خطا در ارسال: {e}")
    
    async def get_updates(self):
        """دریافت پیام‌های جدید"""
        url = self.api_url.format(method="getUpdates")
        params = {
            "offset": self.offset,
            "timeout": Config.POLLING_TIMEOUT
        }
        
        async with aiohttp.ClientSession() as session:
            try:
                async with session.get(url, params=params) as response:
                    return await response.json()
            except Exception as e:
                print(f"❌ خطا در دریافت: {e}")
                return None
    
    async def handle_update(self, update):
        """پردازش یک update"""
        try:
            message = update.get('message', {})
            chat_id = message.get('chat', {}).get('id')
            text = message.get('text', '')
            user_id = message.get('from', {}).get('id')
            
            if not chat_id or not text:
                return
            
            # دستور /start
            if text == '/start':
                welcome = """🇮🇷 **سلام! خوش آمدید به جپحتا بات**

من دستیار هوشمند شما برای:
✅ فیزیک المپیاد
✅ فلسفه و ناسیونالیسم ایرانی
✅ بحث علمی و فکری

💬 **فقط سوال خود را بپرسید!**
من خودم تشخیص می‌دهم چگونه پاسخ دهم.

🔹 از سوالات محترمانه استفاده کنید."""
                await self.send_message(chat_id, welcome)
                return
            
            # پردازش پیام عادی
            print(f"📩 پیام از {user_id}: {text[:50]}...")
            response = self.processor.process_message(user_id, text)
            await self.send_message(chat_id, response)
            
        except Exception as e:
            print(f"❌ خطا در handle_update: {e}")
    
    async def start_polling(self):
        """شروع polling"""
        print("\n🚀 بات شروع به کار کرد!")
        print("⏳ در حال گوش دادن به پیام‌ها...\n")
        
        while True:
            try:
                updates = await self.get_updates()
                
                if updates and updates.get('ok'):
                    for update in updates.get('result', []):
                        await self.handle_update(update)
                        self.offset = update['update_id'] + 1
                
                await asyncio.sleep(1)
                
            except KeyboardInterrupt:
                print("\n👋 بات متوقف شد")
                break
            except Exception as e:
                print(f"❌ خطا: {e}")
                await asyncio.sleep(5)
