import os
import requests
from datetime import datetime, timezone

WEBHOOK_URL = "https://discord.com/api/webhooks/1587882519431225377/d_PGhcnJzxKfstN7TzQiKdDlmXsZq1iZ8pDXRUfCD2SA3c7zpjBbN1spAPk6v1SNmcpo"

def send_alert(title, message, color=3447003):
    payload = {
        "embeds": [{
            "title": title,
            "description": message,
            "color": color,
            "timestamp": datetime.now(timezone.utc).isoformat()
        }]
    }
    r = requests.post(WEBHOOK_URL, json=payload)
    print(f"Status: {r.status_code}")

if __name__ == "__main__":
    send_alert("Bennett Camu Bot Connected! 🚀", "Your Discord channel is now successfully linked to your Bennett University notification bridge.", 65280)
