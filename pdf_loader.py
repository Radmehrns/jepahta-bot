"""
PDF Loader - خواندن و استخراج متن از PDF
"""
import os
import fitz  # PyMuPDF
from typing import List
from config import Config


class PDFLoader:
    """خواندن کتاب‌های PDF"""
    
    def __init__(self):
        self.pdf_folder = Config.PDF_FOLDER
        self._ensure_folder_exists()
    
    def _ensure_folder_exists(self):
        """اطمینان از وجود فولدر"""
        os.makedirs(self.pdf_folder, exist_ok=True)
        print(f"✅ فولدر PDF: {self.pdf_folder}")
    
    def load_all_pdfs(self) -> List[dict]:
        """
        بارگذاری همه PDF ها
        
        Returns:
            لیستی از {filename, text, page_count}
        """
        pdf_files = [f for f in os.listdir(self.pdf_folder) if f.endswith('.pdf')]
        
        if not pdf_files:
            print("⚠️ هیچ PDF یافت نشد!")
            return []
        
        print(f"📚 {len(pdf_files)} فایل PDF پیدا شد")
        
        documents = []
        for pdf_file in pdf_files:
            pdf_path = os.path.join(self.pdf_folder, pdf_file)
            text = self._extract_text(pdf_path)
            
            if text:
                documents.append({
                    'filename': pdf_file,
                    'text': text,
                    'page_count': self._get_page_count(pdf_path)
                })
                print(f"  ✓ {pdf_file} - {len(text)} حرف")
        
        return documents
    
    def _extract_text(self, pdf_path: str) -> str:
        """استخراج متن از یک PDF"""
        try:
            doc = fitz.open(pdf_path)
            text = ""
            
            for page_num in range(len(doc)):
                page = doc[page_num]
                text += page.get_text()
            
            doc.close()
            return text.strip()
            
        except Exception as e:
            print(f"❌ خطا در خواندن {pdf_path}: {e}")
            return ""
    
    def _get_page_count(self, pdf_path: str) -> int:
        """تعداد صفحات PDF"""
        try:
            doc = fitz.open(pdf_path)
            count = len(doc)
            doc.close()
            return count
        except:
            return 0
    
    def get_pdf_count(self) -> int:
        """تعداد PDF های موجود"""
        pdf_files = [f for f in os.listdir(self.pdf_folder) if f.endswith('.pdf')]
        return len(pdf_files)
