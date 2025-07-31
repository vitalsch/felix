
import os
import requests
from dotenv import load_dotenv
from flask import Blueprint, request
from twilio.rest import Client
from datetime import datetime
from media_handler import save_media
from agent import agent
from services.mongo import save_image_record

load_dotenv()

SID = os.getenv("TWILIO_ACCOUNT_SID")
TOKEN = os.getenv("TWILIO_AUTH_TOKEN")
client = Client(SID, TOKEN)

twilio_bp = Blueprint('twilio_bp', __name__)

@twilio_bp.route("/webhook/whatsapp", methods=["POST"])
def whatsapp_webhook():
    data = request.form.to_dict()
    print("[📩 Nachricht empfangen]:", data)

    from_number = data.get("From")
    body = data.get("Body")
    num_media = int(data.get("NumMedia", 0))

    if num_media > 0:
        media_url = data.get("MediaUrl0")
        media_type = data.get("MediaContentType0")
        filename = save_media(media_url, media_type)
        save_image_record(from_number, filename)

        response = f"🖼️ Bild empfangen und gespeichert unter {filename}"
    else:
        try:
            response = agent.run(body)
        except Exception as e:
            response = f"❌ Fehler: {str(e)}"

    client.messages.create(
        from_='whatsapp:+14155238886',
        to=from_number,
        body=response
    )

    return "OK", 200
