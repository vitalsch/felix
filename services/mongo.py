
from pymongo import MongoClient
from datetime import datetime

client = MongoClient("mongodb://localhost:27017")
db = client["finanzbot"]
bilder = db["bilder"]

def save_image_record(sender: str, filepath: str):
    bilder.insert_one({
        "sender": sender,
        "filepath": filepath,
        "timestamp": datetime.utcnow()
    })
