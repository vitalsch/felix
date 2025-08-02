from flask import Flask
from routes import twilio_bp
from dotenv import load_dotenv
import os

load_dotenv()

app = Flask(__name__)
app.config['IMAGE_SAVE_PATH'] = os.getenv("IMAGE_SAVE_PATH")

app.register_blueprint(twilio_bp)

if __name__ == "__main__":
    app.run(port=5000, debug=True)
