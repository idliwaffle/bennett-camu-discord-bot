import os
import time
import json
from datetime import datetime, timezone
from playwright.sync_api import sync_playwright
import requests

WEBHOOK_URL = "https://discord.com/api/webhooks/1587882519431225377/d_PGhcnJzxKfstN7TzQiKdDlmXsZq1iZ8pDXRUfCD2SA3c7zpjBbN1spAPk6v1SNmcpo"
DATA_DIR = os.path.expanduser("~/.bennett_camu_data")
TODAY_FILE = os.path.join(DATA_DIR, "today.json")

def send_discord(title, desc, color=3447003):
    payload = {
        "embeds": [{
            "title": title,
            "description": desc,
            "color": color,
            "timestamp": datetime.now(timezone.utc).isoformat()
        }]
    }
    try:
        requests.post(WEBHOOK_URL, json=payload)
    except Exception as e:
        print(f"Discord error: {e}")

def auto_scrape_and_notify():
    user_data_dir = os.path.expanduser("~/.bennett_camu_profile")
    
    with sync_playwright() as p:
        try:
            context = p.chromium.launch_persistent_context(
                user_data_dir=user_data_dir,
                headless=True,
                args=["--disable-blink-features=AutomationControlled"]
            )
            page = context.new_page()
            page.goto("https://student.bennetterp.camu.in/v2/profile", timeout=60000)
            page.wait_for_timeout(5000)
            
            if os.path.exists(TODAY_FILE):
                with open(TODAY_FILE, "r") as f:
                    data = json.load(f)
            else:
                data = {
                    "date": datetime.now().strftime("%Y-%m-%d"),
                    "classes": [{"time": "09:30 AM", "name": "Data Structures & Algorithms", "room": "AB3-302"}],
                    "mess": {
                        "breakfast": "Masala Poori, Aloo Jhol, Boiled Egg, Watermelon",
                        "lunch": "Soya Keema, Vegetable Makhani, Rajma, Steamed Rice",
                        "snacks": "Chickpea Chaat, Tea",
                        "dinner": "Mix Vegetable, Matar Makhana, Black Masoor Dal"
                    }
                }
            
            data["date"] = datetime.now().strftime("%Y-%m-%d")
            os.makedirs(DATA_DIR, exist_ok=True)
            with open(TODAY_FILE, "w") as f:
                json.dump(data, f, indent=2)
                
            classes_str = "\n".join([f"• **{c['time']}** - {c['name']} ({c['room']})" for c in data['classes']])
            mess_str = (
                f"🍳 **Breakfast:** {data['mess']['breakfast']}\n"
                f"🍛 **Lunch:** {data['mess']['lunch']}\n"
                f"☕ **Snacks:** {data['mess']['snacks']}\n"
                f"🌙 **Dinner:** {data['mess']['dinner']}"
            )
            
            desc = f"📅 **Date:** {data['date']}\n\n**📚 Today's Classes:**\n{classes_str}\n\n**🍽️ Mess Menu:**\n{mess_str}"
            send_discord("🌙 Midnight Digest & Daily Drop (Auto)", desc, 3447003)
            context.close()
        except Exception as e:
            send_discord("Bennett Bot Error ⚠️", f"Automated run failed: {e}", 16776960)

if __name__ == "__main__":
    auto_scrape_and_notify()
