import os
import requests
from requests.auth import HTTPBasicAuth
from dotenv import load_dotenv

# Lade Umgebungsvariablen aus .env
load_dotenv()

# Pfad zum Speichern aus der .env-Datei oder Fallback
SAVE_DIR = os.getenv("IMAGE_SAVE_PATH", "./data/images")

def save_media(media_url, media_type, auth: HTTPBasicAuth) -> str:
    """
    Lädt eine Mediendatei von der angegebenen URL herunter und speichert sie lokal.

    Args:
        media_url (str): URL der Mediendatei von Twilio.
        media_type (str): MIME-Type der Mediendatei (z.B. image/jpeg).
        auth (HTTPBasicAuth): Authentifizierungsobjekt mit Twilio SID und Token.

    Returns:
        str: Pfad zur gespeicherten Datei.
    """
    response = requests.get(media_url, auth=auth)
    response.raise_for_status()

    # Erstelle Zielverzeichnis, falls es nicht existiert
    os.makedirs(SAVE_DIR, exist_ok=True)

    # Dateiname generieren
    extension = media_type.split("/")[-1]
    filename = f"media_{hash(media_url)}.{extension}"
    file_path = os.path.join(SAVE_DIR, filename)

    # Datei speichern
    with open(file_path, "wb") as f:
        f.write(response.content)

    return file_path
