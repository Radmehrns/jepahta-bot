"""
تنظیمات و Configuration
"""
import os
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

class Config:
    """تنظیمات اصلی بات"""
    
    # Bale Bot
    BALE_TOKEN = os.getenv("BALE_TOKEN")
    BALE_API_URL = "https://tapi.bale.ai/bot{token}/{method}"
    
    # Groq AI
    GROQ_API_KEY = os.getenv("GROQ_API_KEY")
    GROQ_MODEL = os.getenv("GROQ_MODEL", "mixtral-8x7b-32768")
    
    # Knowledge Base
    PDF_FOLDER = "knowledge_base/pdfs"
    INDEX_FOLDER = "knowledge_base/index"
    
    # RAG Settings
    CHUNK_SIZE = 1000
    CHUNK_OVERLAP = 200
    TOP_K_RESULTS = 3
    
    # Bot Settings
    MAX_MESSAGE_LENGTH = 4000
    POLLING_TIMEOUT = 30
    
    @staticmethod
    def validate():
        """بررسی توکن‌ها"""
        if not Config.BALE_TOKEN:
            raise ValueError("❌ BALE_TOKEN در .env موجود نیست!")
        if not Config.GROQ_API_KEY:
            raise ValueError("❌ GROQ_API_KEY در .env موجود نیست!")
        print("✅ تنظیمات بارگذاری شد")
