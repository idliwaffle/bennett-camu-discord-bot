import os
import requests
from datetime import datetime, timezone

WEBHOOK_URL = "https://discord.com/api/webhooks/1587882519431225377/d_PGhcnJzxKfstN7TzQiKdDlmXsZq1iZ8pDXRUfCD2SA3c7zpjBbN1spAPk6v1SNmcpo"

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
        r = requests.post(WEBHOOK_URL, json=payload)
        return r.status_code == 204
    except Exception as e:
        print(f"Discord error: {e}")
        return False

if __name__ == "__main__":
    send_discord("Bennett Pipeline Test 🚀", "Two-part pipeline (Class Timetable + Mess Menu 12:00 AM drop) initialized successfully.", 65280)
