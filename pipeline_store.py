import os
import json
import requests
from datetime import datetime, timezone

DATA_DIR = os.path.expanduser("~/.bennett_camu_data")
os.makedirs(DATA_DIR, exist_ok=True)
TODAY_FILE = os.path.join(DATA_DIR, "today.json")

def load_daily_data():
    if os.path.exists(TODAY_FILE):
        with open(TODAY_FILE, "r") as f:
            return json.load(f)
    return None

def save_daily_data(data):
    with open(TODAY_FILE, "w") as f:
        json.dump(data, f, indent=2)

# Sample structure for a daily payload
# {
#   "date": "2026-03-31",
#   "classes": [
#     {"time": "09:00 AM", "name": "Data Structures", "room": "AB1-204"},
#     {"time": "11:00 AM", "name": "Database Management", "room": "AB2-105"}
#   ],
#   "mess": {
#     "breakfast": "Aloo Paratha, Curd, Tea",
#     "lunch": "Rajma Chawal, Salad, Raita",
#     "snacks": "Samosa, Chai",
#     "dinner": "Paneer Butter Masala, Roti, Dal"
#   }
# }
