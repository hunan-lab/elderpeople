import sqlite3
import numpy as np
import datetime
import json
import os

class VectorMemoryEngine:
    def __init__(self, db_path="c:/3/elderpeople/guardian_v2.db"):
        self.conn = sqlite3.connect(db_path, check_same_thread=False)
        self.cursor = self.conn.cursor()
        self._init_db()

    def _init_db(self):
        self.cursor.execute('''CREATE TABLE IF NOT EXISTS long_term_memory 
                             (id INTEGER PRIMARY KEY, content TEXT, vector BLOB, type TEXT, timestamp DATETIME)''')
        self.cursor.execute('''CREATE TABLE IF NOT EXISTS emergency_logs 
                             (id INTEGER PRIMARY KEY, event TEXT, status TEXT, timestamp DATETIME)''')
        self.conn.commit()

    def _mock_embedding(self, text):
        """模擬 Mimo v2.5 的 Embedding 向量生成 (128維)"""
        np.random.seed(sum(ord(c) for c in text) % 1000)
        return np.random.rand(128).astype(np.float32)

    def save_memory(self, content, mem_type="General"):
        vector = self._mock_embedding(content).tobytes()
        self.cursor.execute("INSERT INTO long_term_memory (content, vector, type, timestamp) VALUES (?, ?, ?, ?)",
                           (content, vector, mem_type, datetime.datetime.now()))
        self.conn.commit()

    def search_memory(self, query, top_k=2):
        """模擬 FAISS 的向量相似度檢索"""
        query_vec = self._mock_embedding(query)
        self.cursor.execute("SELECT content, vector FROM long_term_memory")
        rows = self.cursor.fetchall()
        
        results = []
        for content, vec_blob in rows:
            vec = np.frombuffer(vec_blob, dtype=np.float32)
            score = np.dot(query_vec, vec) # 餘弦相似度模擬
            results.append((content, score))
        
        # 按得分排序
        results.sort(key=lambda x: x[1], reverse=True)
        return [r[0] for r in results[:top_k]]

    def log_emergency(self, event):
        self.cursor.execute("INSERT INTO emergency_logs (event, status, timestamp) VALUES (?, ?, ?)",
                           (event, "ACTIVE", datetime.datetime.now()))
        self.conn.commit()
