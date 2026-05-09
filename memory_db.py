import sqlite3
import datetime
import json

class MemoryManager:
    def __init__(self, db_path="c:/3/elderpeople/elderly_guardian.db"):
        self.conn = sqlite3.connect(db_path, check_same_thread=False)
        self.create_tables()

    def create_tables(self):
        cursor = self.conn.cursor()
        # Health & Medication records
        cursor.execute('''CREATE TABLE IF NOT EXISTS health_records 
                         (id INTEGER PRIMARY KEY, type TEXT, content TEXT, timestamp DATETIME)''')
        # Conversation history for context
        cursor.execute('''CREATE TABLE IF NOT EXISTS conversations 
                         (id INTEGER PRIMARY KEY, role TEXT, content TEXT, sentiment TEXT, timestamp DATETIME)''')
        # User Profile & Habits
        cursor.execute('''CREATE TABLE IF NOT EXISTS user_profile 
                         (key TEXT PRIMARY KEY, value TEXT)''')
        self.conn.commit()

    def add_health_record(self, record_type, content):
        cursor = self.conn.cursor()
        cursor.execute("INSERT INTO health_records (type, content, timestamp) VALUES (?, ?, ?)",
                       (record_type, content, datetime.datetime.now()))
        self.conn.commit()

    def get_recent_health_info(self, limit=5):
        cursor = self.conn.cursor()
        cursor.execute("SELECT content, timestamp FROM health_records ORDER BY timestamp DESC LIMIT ?", (limit,))
        return cursor.fetchall()

    def log_conversation(self, role, content, sentiment="Neutral"):
        cursor = self.conn.cursor()
        cursor.execute("INSERT INTO conversations (role, content, sentiment, timestamp) VALUES (?, ?, ?, ?)",
                       (role, content, sentiment, datetime.datetime.now()))
        self.conn.commit()

    def query_memory(self, keywords):
        cursor = self.conn.cursor()
        query = f"%{keywords}%"
        cursor.execute("SELECT content FROM health_records WHERE content LIKE ? LIMIT 3", (query,))
        return [row[0] for row in cursor.fetchall()]

    def init_demo_data(self):
        self.add_health_record("Medication", "早上 8 點已服用血壓藥 (Amlodipine)")
        self.add_health_record("Habit", "長者喜歡在下午 3 點喝熱茶")
        self.add_health_record("Health", "最近血壓穩定，維持在 120/80")
        self.conn.commit()
