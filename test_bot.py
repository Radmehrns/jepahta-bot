"""
Test Script - تست اجزای بات
"""
import sys

def test_imports():
    """تست import ها"""
    print("🔄 تست import ها...")
    try:
        from config import Config
        from groq_provider import GroqProvider
        from pdf_loader import PDFLoader
        from rag_engine import RAGEngine
        from message_processor import MessageProcessor
        from bale_handler import BaleHandler
        print("✅ همه import ها موفق")
        return True
    except Exception as e:
        print(f"❌ خطا در import: {e}")
        return False

def test_config():
    """تست config"""
    print("\n🔄 تست تنظیمات...")
    try:
        from config import Config
        Config.validate()
        print("✅ تنظیمات صحیح")
        return True
    except Exception as e:
        print(f"❌ خطا در config: {e}")
        return False

def test_groq():
    """تست اتصال Groq"""
    print("\n🔄 تست Groq API...")
    try:
        from groq_provider import GroqProvider
        groq = GroqProvider()
        if groq.test_connection():
            print("✅ Groq متصل است")
            return True
        else:
            print("❌ Groq متصل نیست")
            return False
    except Exception as e:
        print(f"❌ خطا در Groq: {e}")
        return False

def test_pdf_loader():
    """تست PDF loader"""
    print("\n🔄 تست PDF Loader...")
    try:
        from pdf_loader import PDFLoader
        loader = PDFLoader()
        count = loader.get_pdf_count()
        print(f"✅ PDF Loader آماده - {count} فایل")
        return True
    except Exception as e:
        print(f"❌ خطا در PDF Loader: {e}")
        return False

def test_simple_message():
    """تست پردازش یک پیام ساده"""
    print("\n🔄 تست پردازش پیام...")
    try:
        from message_processor import MessageProcessor
        processor = MessageProcessor()
        
        test_message = "سلام"
        print(f"   پیام تست: {test_message}")
        
        response = processor.process_message(12345, test_message)
        print(f"   پاسخ: {response[:100]}...")
        print("✅ پردازش پیام موفق")
        return True
    except Exception as e:
        print(f"❌ خطا در پردازش: {e}")
        return False

def main():
    print("=" * 50)
    print("🧪 تست جپحتا بات")
    print("=" * 50)
    
    tests = [
        ("Import ها", test_imports),
        ("تنظیمات", test_config),
        ("Groq API", test_groq),
        ("PDF Loader", test_pdf_loader),
        ("پردازش پیام", test_simple_message)
    ]
    
    results = []
    for name, test_func in tests:
        try:
            result = test_func()
            results.append((name, result))
        except Exception as e:
            print(f"❌ خطای غیرمنتظره در {name}: {e}")
            results.append((name, False))
    
    print("\n" + "=" * 50)
    print("📊 نتایج:")
    print("=" * 50)
    
    for name, result in results:
        status = "✅" if result else "❌"
        print(f"{status} {name}")
    
    passed = sum(1 for _, result in results if result)
    total = len(results)
    
    print(f"\n🎯 نتیجه: {passed}/{total} تست موفق")
    
    if passed == total:
        print("\n✅ همه چیز آماده است! می‌توانید بات را اجرا کنید:")
        print("   python main.py")
    else:
        print("\n⚠️ برخی تست‌ها ناموفق بودند. لطفاً خطاها را بررسی کنید.")

if __name__ == "__main__":
    main()
