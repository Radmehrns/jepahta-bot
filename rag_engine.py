"""
RAG Engine - جستجوی معنایی در کتاب‌ها
"""
import os
import pickle
from typing import List
from sentence_transformers import SentenceTransformer
import faiss
import numpy as np
from pdf_loader import PDFLoader
from config import Config


class RAGEngine:
    """موتور جستجوی معنایی (RAG)"""
    
    def __init__(self):
        self.pdf_loader = PDFLoader()
        self.index_folder = Config.INDEX_FOLDER
        self.chunk_size = Config.CHUNK_SIZE
        self.chunk_overlap = Config.CHUNK_OVERLAP
        self.top_k = Config.TOP_K_RESULTS
        
        # مدل embedding
        print("🔄 بارگذاری مدل embedding...")
        self.model = SentenceTransformer('all-MiniLM-L6-v2')
        print("✅ مدل embedding آماده")
        
        # Index و chunks
        self.index = None
        self.chunks = []
        
        self._ensure_folder_exists()
    
    def _ensure_folder_exists(self):
        """اطمینان از وجود فولدر index"""
        os.makedirs(self.index_folder, exist_ok=True)
    
    def build_index(self):
        """ساخت index از PDF ها"""
        print("\n📚 شروع ساخت index...")
        
        # بارگذاری PDF ها
        documents = self.pdf_loader.load_all_pdfs()
        
        if not documents:
            print("⚠️ هیچ PDF برای index سازی وجود ندارد!")
            return False
        
        # تبدیل به chunks
        print("✂️ تقسیم به chunks...")
        all_chunks = []
        for doc in documents:
            chunks = self._split_text(doc['text'], doc['filename'])
            all_chunks.extend(chunks)
        
        self.chunks = all_chunks
        print(f"✅ {len(self.chunks)} chunk ساخته شد")
        
        # ساخت embeddings
        print("🔄 ساخت embeddings...")
        texts = [chunk['text'] for chunk in self.chunks]
        embeddings = self.model.encode(texts, show_progress_bar=True)
        
        # ساخت FAISS index
        print("🔄 ساخت FAISS index...")
        dimension = embeddings.shape[1]
        self.index = faiss.IndexFlatL2(dimension)
        self.index.add(embeddings.astype('float32'))
        
        print(f"✅ Index ساخته شد - {self.index.ntotal} vector")
        
        # ذخیره index
        self._save_index()
        
        return True
    
    def load_index(self):
        """بارگذاری index ذخیره‌شده"""
        index_path = os.path.join(self.index_folder, 'faiss.index')
        chunks_path = os.path.join(self.index_folder, 'chunks.pkl')
        
        if not os.path.exists(index_path) or not os.path.exists(chunks_path):
            print("⚠️ Index موجود نیست. در حال ساخت...")
            return self.build_index()
        
        try:
            self.index = faiss.read_index(index_path)
            with open(chunks_path, 'rb') as f:
                self.chunks = pickle.load(f)
            print(f"✅ Index بارگذاری شد - {len(self.chunks)} chunk")
            return True
        except Exception as e:
            print(f"❌ خطا در بارگذاری index: {e}")
            return self.build_index()
    
    def _save_index(self):
        """ذخیره index"""
        index_path = os.path.join(self.index_folder, 'faiss.index')
        chunks_path = os.path.join(self.index_folder, 'chunks.pkl')
        
        try:
            faiss.write_index(self.index, index_path)
            with open(chunks_path, 'wb') as f:
                pickle.dump(self.chunks, f)
            print("💾 Index ذخیره شد")
        except Exception as e:
            print(f"❌ خطا در ذخیره index: {e}")
    
    def search(self, query: str) -> str:
        """
        جستجوی معنایی
        
        Args:
            query: سوال کاربر
        
        Returns:
            context مرتبط از کتاب‌ها
        """
        if self.index is None or len(self.chunks) == 0:
            return ""
        
        try:
            # embedding سوال
            query_embedding = self.model.encode([query])
            
            # جستجو در index
            distances, indices = self.index.search(
                query_embedding.astype('float32'), 
                self.top_k
            )
            
            # استخراج نتایج
            results = []
            for idx in indices[0]:
                if idx < len(self.chunks):
                    chunk = self.chunks[idx]
                    results.append(f"📖 {chunk['source']}:\n{chunk['text']}\n")
            
            return "\n---\n".join(results)
            
        except Exception as e:
            print(f"❌ خطا در جستجو: {e}")
            return ""
    
    def _split_text(self, text: str, source: str) -> List[dict]:
        """تقسیم متن به chunks"""
        chunks = []
        start = 0
        
        while start < len(text):
            end = start + self.chunk_size
            chunk_text = text[start:end]
            
            chunks.append({
                'text': chunk_text.strip(),
                'source': source
            })
            
            start += (self.chunk_size - self.chunk_overlap)
        
        return chunks
    
    def has_pdfs(self) -> bool:
        """بررسی وجود PDF"""
        return self.pdf_loader.get_pdf_count() > 0
