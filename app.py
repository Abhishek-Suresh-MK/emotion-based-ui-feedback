from flask import Flask, render_template, request, jsonify
import sqlite3
from datetime import datetime

app = Flask(__name__)

# SQLite DB setup
DB_NAME = "emotion_log.db"

def init_db():
    conn = sqlite3.connect(DB_NAME)
    c = conn.cursor()
    c.execute('''
        CREATE TABLE IF NOT EXISTS emotions (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            page TEXT,
            emotion TEXT,
            confidence REAL,
            timestamp TEXT
        )
    ''')
    conn.commit()
    conn.close()

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/home')
def home():
    return render_template('home.html')

@app.route('/profile')
def profile():
    return render_template('profile.html')

@app.route('/checkout')
def checkout():
    return render_template('checkout.html')

@app.route('/dashboard')
def dashboard():
    return render_template('dashboard.html')

@app.route('/log_emotion', methods=['POST'])
def log_emotion():
    data = request.json
    page = data.get('page')
    emotion = data.get('emotion')
    confidence = data.get('confidence')
    timestamp = datetime.now().isoformat(timespec='seconds')

    conn = sqlite3.connect(DB_NAME)
    c = conn.cursor()
    c.execute('INSERT INTO emotions (page, emotion, confidence, timestamp) VALUES (?, ?, ?, ?)',
              (page, emotion, confidence, timestamp))
    conn.commit()
    conn.close()

    return jsonify({'status': 'success'}), 200

@app.route('/update_current_page', methods=['POST'])
def update_current_page():
    current_page = request.get_data(as_text=True)

    with open("current_page.txt", "w") as f:
        f.write(current_page)

    return jsonify({"status": "page updated"})

@app.route('/get_emotion_data')
def get_emotion_data():
    conn = sqlite3.connect(DB_NAME)
    c = conn.cursor()
    c.execute('SELECT page, emotion, COUNT(*) FROM emotions GROUP BY page, emotion')
    data = c.fetchall()
    conn.close()

    emotion_summary = {}
    for page, emotion, count in data:
        if page not in emotion_summary:
            emotion_summary[page] = {}
        emotion_summary[page][emotion] = count

    return jsonify(emotion_summary)

if __name__ == '__main__':
    init_db()
    app.run(debug=True)
