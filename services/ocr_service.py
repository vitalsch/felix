import os
import sqlite3
from PIL import Image
import pytesseract

DB_PATH = os.getenv("SQLITE_DB_PATH", "./data/images.db")

def extract_text_from_image(image_path: str) -> str:
    try:
        img = Image.open(image_path)
        text = pytesseract.image_to_string(img, lang='deu+eng')  # Deutsch + Englisch
        return text.strip()
    except Exception as e:
        print(f"[❌ Fehler bei OCR] {image_path}: {e}")
        return ""

def analyze_unprocessed_images():
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()

    # Neue Spalte hinzufügen, falls nicht vorhanden
    try:
        cursor.execute("ALTER TABLE images ADD COLUMN text TEXT")
    except sqlite3.OperationalError:
        pass  # Spalte existiert bereits

    # Finde Bilder ohne Text
    cursor.execute("SELECT id, file_path FROM images WHERE text IS NULL OR text = ''")
    rows = cursor.fetchall()

    for row in rows:
        img_id, file_path = row
        print(f"[🔍 Analysiere] {file_path}")
        text = extract_text_from_image(file_path)
        cursor.execute("UPDATE images SET text = ? WHERE id = ?", (text, img_id))

    conn.commit()
    conn.close()
    print(f"[✅ Fertig] {len(rows)} Bilder analysiert.")
