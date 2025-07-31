
import os
import requests
from datetime import datetime

SAVE_DIR = "/Users/vital/Desktop/Rechnungen"

def save_media(url: str, content_type: str) -> str:
    ext = content_type.split("/")[-1]
    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    filename = f"whatsapp_{timestamp}.{ext}"
    full_path = os.path.join(SAVE_DIR, filename)

    response = requests.get(url)
    response.raise_for_status()

    with open(full_path, "wb") as f:
        f.write(response.content)

    return full_path
