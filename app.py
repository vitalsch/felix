
from flask import Flask
from flask_cors import CORS
from twilio_bp import twilio_bp

app = Flask(__name__)
CORS(app)
app.register_blueprint(twilio_bp)

@app.route("/")
def index():
    return "Agent-System mit Bildspeicherung aktiv."

if __name__ == "__main__":
    print("[🚀 Flask-App gestartet]")
    app.run(debug=True, host="0.0.0.0", port=5050)
