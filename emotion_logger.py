import sqlite3
from datetime import datetime

def init_db():
    conn = sqlite3.connect('emotion_log.db')
    c = conn.cursor()
    c.execute('''CREATE TABLE IF NOT EXISTS emotions
                 (id INTEGER PRIMARY KEY AUTOINCREMENT,
                  page TEXT,
                  emotion TEXT,
                  confidence REAL,
                  timestamp TEXT)''')
    conn.commit()
    conn.close()

def log_emotion(page, emotion, confidence):
    conn = sqlite3.connect('emotion_log.db')
    c = conn.cursor()
    c.execute('INSERT INTO emotions (page, emotion, confidence, timestamp) VALUES (?, ?, ?, ?)',
              (page, emotion, confidence, datetime.now().isoformat()))
    conn.commit()
    conn.close()

def get_emotion_summary():
    conn = sqlite3.connect('emotion_log.db')
    c = conn.cursor()
    c.execute('SELECT page, emotion, COUNT(*) FROM emotions GROUP BY page, emotion')
    results = c.fetchall()
    conn.close()

    data = {}
    for page, emotion, count in results:
        if page not in data:
            data[page] = {}
        data[page][emotion] = count
    return data
