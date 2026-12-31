import os
import json

DATA_DIR = os.path.expanduser("~/.bennett_camu_data")
TODAY_FILE = os.path.join(DATA_DIR, "today.json")

real_wednesday_data = {
    "date": "2026-12-30",
    "classes": [
        {"time": "09:30 AM", "name": "Data Structures & Algorithms", "room": "AB3-302"},
        {"time": "11:30 AM", "name": "Object Oriented Programming", "room": "AB1-104"},
        {"time": "02:00 PM", "name": "Computer Networks Lab", "room": "Lab 4"}
    ],
    "mess": {
        "breakfast": "Masala Poori, Aloo Jhol, Boiled Egg, Watermelon, Sweet milk Daliya, Bread & Milk/Tea/Coffee",
        "lunch": "Soya Keema, Vegetable Makhani, Rajma, Steamed Rice, Roti, Laccha Onion, Curd, Sambar",
        "snacks": "Chickpea Chaat, Sweet & Green Chutney, Tea, Iced Tea",
        "dinner": "Mix Vegetable, Matar Makhana, Black Masoor Dal, Steamed Rice, Roti, Shahi Tukda, Chatpata Beetroot, Manchow Soup"
    }
}

os.makedirs(DATA_DIR, exist_ok=True)
with open(TODAY_FILE, "w") as f:
    json.dump(real_wednesday_data, f, indent=2)

print("Updated today.json with exact Wednesday mess menu.")
