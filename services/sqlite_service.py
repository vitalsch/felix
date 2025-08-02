import sqlite3
import os

DB_PATH = os.path.join(os.path.dirname(__file__), '..', 'images.db')

def save_image_record(sender, file_path):
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS images (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            sender TEXT,
            file_path TEXT
        )
    """)
    cursor.execute("INSERT INTO images (sender, file_path) VALUES (?, ?)", (sender, file_path))
    conn.commit()
    conn.close()
