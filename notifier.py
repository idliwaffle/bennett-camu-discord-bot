import os
import requests
from datetime import datetime

# Configuration
DISCORD_WEBHOOK_URL = os.environ.get("DISCORD_WEBHOOK_URL", "YOUR_DISCORD_WEBHOOK_HERE")

def send_discord_notification(title, message):
    if "YOUR_DISCORD_WEBHOOK" in DISCORD_WEBHOOK_URL:
        print("Please set your DISCORD_WEBHOOK_URL environment variable or update the script.")
        return False
    
    payload = {
        "embeds": [{
            "title": title,
            "description": message,
            "color": 3447003, # Blue
            "timestamp": datetime.utcnow().isoformat()
        }]
    }
    
    response = requests.post(DISCORD_WEBHOOK_URL, json=payload)
    if response.status_code == 204:
        print("Notification sent successfully!")
        return True
    else:
        print(f"Failed to send notification: {response.status_code}, {response.text}")
        return false

if __name__ == "__main__":
    print("Test script loaded.")
