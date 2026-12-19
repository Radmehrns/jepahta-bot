"""
Main - نقطه ورود اصلی
"""
import asyncio
from config import Config
from bale_handler import BaleHandler


def main():
    """شروع بات"""
    print("=" * 50)
    print("🇮🇷 جپحتا بات - JPAHTA Bot")
    print("=" * 50)
    
    # بررسی تنظیمات
    try:
        Config.validate()
    except ValueError as e:
        print(e)
        return
    
    # شروع Bale bot
    handler = BaleHandler()
    asyncio.run(handler.start_polling())


if __name__ == "__main__":
    main()
