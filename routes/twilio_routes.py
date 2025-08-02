from flask import Blueprint, request
from requests.auth import HTTPBasicAuth
from services.sqlite_service import save_image_record
from media.media_handler import save_media
import os

twilio_bp = Blueprint('twilio_bp', __name__)

ACCOUNT_SID = os.getenv("TWILIO_ACCOUNT_SID")
AUTH_TOKEN = os.getenv("TWILIO_AUTH_TOKEN")

@twilio_bp.route("/webhook/whatsapp", methods=["POST"])
def whatsapp_webhook():
    data = request.form.to_dict()
    from_number = data.get("From")
    num_media = int(data.get("NumMedia", 0))

    if num_media > 0:
        media_url = data.get("MediaUrl0")
        media_type = data.get("MediaContentType0")
        file_path = save_media(media_url, media_type, auth=HTTPBasicAuth(ACCOUNT_SID, AUTH_TOKEN))
        save_image_record(from_number, file_path)
        return "Bild empfangen und gespeichert.", 200

    return "Kein Bild enthalten.", 200
