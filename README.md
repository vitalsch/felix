
# Felix – WhatsApp Finanzbot 🤖💬

Dieses Projekt empfängt WhatsApp-Nachrichten (inkl. Bilder), speichert empfangene Belege lokal und nutzt einen lokalen LLaMA-3-Agenten zur Analyse und Beantwortung.

## Funktionen

- Empfängt Bilder via Twilio WhatsApp API
- Speichert Belege lokal unter `/Users/vital/Desktop/Rechnungen`
- Legt Metadaten in MongoDB ab
- Nutzt LLaMA 3 (70B) lokal via Ollama
- Unterstützt Agenten-Tools (z. B. Summenberechnung)
- Flask API + Twilio Webhook

## Setup

```bash
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
cp .env.example .env
# Trage deine Twilio-Credentials in .env ein
python app.py
```

## Ordnerstruktur

- `app.py`: Flask-Anwendung
- `twilio_bp.py`: Webhook für WhatsApp
- `media_handler.py`: lädt Bilder herunter
- `agent.py`: LLM-Agent
- `services/`: MongoDB, Rechenservice, OCR etc.
