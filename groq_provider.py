"""
Groq AI Provider - اتصال به Groq
"""
from groq import Groq
from config import Config


class GroqProvider:
    """مدیریت Groq API"""
    
    def __init__(self):
        self.client = Groq(api_key=Config.GROQ_API_KEY)
        self.model = Config.GROQ_MODEL
        print(f"✅ Groq متصل شد - مدل: {self.model}")
    
    def generate_response(self, system_prompt: str, user_message: str, context: str = "") -> str:
        """
        تولید پاسخ از Groq
        
        Args:
            system_prompt: پرامپت سیستم
            user_message: پیام کاربر
            context: context از RAG (اختیاری)
        
        Returns:
            پاسخ تولید شده
        """
        try:
            # اگر context داریم، به پیام اضافه کن
            if context:
                enhanced_message = f"""**Context از کتاب‌ها:**
{context}

**سوال کاربر:**
{user_message}"""
            else:
                enhanced_message = user_message
            
            # فراخوانی Groq API
            response = self.client.chat.completions.create(
                model=self.model,
                messages=[
                    {"role": "system", "content": system_prompt},
                    {"role": "user", "content": enhanced_message}
                ],
                temperature=0.7,
                max_tokens=2000,
                top_p=0.9
            )
            
            # استخراج پاسخ
            answer = response.choices[0].message.content
            return answer
            
        except Exception as e:
            print(f"❌ خطا در Groq: {e}")
            return "متأسفم، در حال حاضر مشکلی پیش آمده. لطفاً دوباره تلاش کنید."
    
    def test_connection(self) -> bool:
        """تست اتصال به Groq"""
        try:
            response = self.generate_response(
                system_prompt="تو یک دستیار هوشمند هستی.",
                user_message="سلام، تست"
            )
            print(f"✅ تست Groq موفق: {response[:50]}...")
            return True
        except Exception as e:
            print(f"❌ تست Groq ناموفق: {e}")
            return False
