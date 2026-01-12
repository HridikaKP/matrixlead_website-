import sqlite3
from flask import Flask, request, jsonify, render_template, send_from_directory
import os

app = Flask(__name__)

# Database Setup
DB_NAME = "leads.db"

def init_db():
    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS leads (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL,
            email TEXT NOT NULL,
            phone TEXT NOT NULL,
            city TEXT NOT NULL,
            service TEXT NOT NULL,
            message TEXT,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        )
    ''')
    conn.commit()
    conn.close()

# Initialize database on start
init_db()

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/submit-lead', methods=['POST'])
def submit_lead():
    data = request.json
    
    name = data.get('name')
    email = data.get('email')
    phone = data.get('phone')
    city = data.get('city')
    service = data.get('service')
    message = data.get('message')

    if not all([name, email, phone, city, service]):
        return jsonify({"error": "Missing required fields"}), 400

    try:
        conn = sqlite3.connect(DB_NAME)
        cursor = conn.cursor()
        cursor.execute('''
            INSERT INTO leads (name, email, phone, city, service, message)
            VALUES (?, ?, ?, ?, ?, ?)
        ''', (name, email, phone, city, service, message))
        conn.commit()
        conn.close()
        return jsonify({"message": "Lead submitted successfully!"}), 201
    except Exception as e:
        return jsonify({"error": str(e)}), 500

@app.route('/admin')
def admin():
    try:
        conn = sqlite3.connect(DB_NAME)
        cursor = conn.cursor()
        cursor.execute('SELECT * FROM leads ORDER BY created_at DESC')
        leads = cursor.fetchall()
        conn.close()
        return render_template('admin.html', leads=leads)
    except Exception as e:
        return f"Error: {str(e)}"

if __name__ == '__main__':
    app.run(debug=True, port=8080)
