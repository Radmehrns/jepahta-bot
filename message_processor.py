"""
Message Processor - پردازش و مسیریابی پیام‌ها
"""
from groq_provider import GroqProvider
from rag_engine import RAGEngine
from prompts import get_system_prompt, is_inappropriate, WARNING_MESSAGE


class MessageProcessor:
    """پردازش پیام‌های کاربر"""
    
    def __init__(self):
        self.groq = GroqProvider()
        self.rag = RAGEngine()
        self.user_warnings = {}  # {user_id: warning_count}
        
        # بارگذاری RAG
        print("\n🔄 بارگذاری RAG Engine...")
        if self.rag.has_pdfs():
            self.rag.load_index()
        else:
            print("⚠️ هیچ PDF موجود نیست. RAG غیرفعال است.")
    
    def process_message(self, user_id: int, message: str) -> str:
        """
        پردازش پیام کاربر
        
        Args:
            user_id: شناسه کاربر
            message: پیام کاربر
        
        Returns:
            پاسخ بات
        """
        # بررسی نامناسب بودن
        if is_inappropriate(message):
            self.user_warnings[user_id] = self.user_warnings.get(user_id, 0) + 1
            warning_count = self.user_warnings[user_id]
            return f"{WARNING_MESSAGE}\n\n⚠️ هشدار #{warning_count}"
        
        # تشخیص نوع سوال و انتخاب prompt
        system_prompt = get_system_prompt(message)
        
        # جستجو در کتاب‌ها (اگر موجود باشد)
        context = ""
        if self.rag.index is not None:
            context = self.rag.search(message)
        
        # تولید پاسخ
        response = self.groq.generate_response(
            system_prompt=system_prompt,
            user_message=message,
            context=context
        )
        
        return response
