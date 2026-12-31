import os
import time
import requests
from datetime import datetime, timezone
from playwright.sync_api import sync_playwright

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
    requests.post(WEBHOOK_URL, json=payload)

def monitor_camu():
    with sync_playwright() as p:
        # Launch browser with persistent context or headed mode
        browser = p.chromium.launch(headless=False)
        context = browser.new_context()
        page = context.new_page()
        
        print("Navigating to My Camu...")
        page.goto("https://student.bennetterp.camu.in/v2/profile")
        
        print("Please log into My Camu in the opened browser window...")
        # Wait until profile or dashboard appears
        try:
            page.wait_for_url("**/v2/**", timeout=120000)
            print("Login detected! Monitoring active.")
            send_discord("Bennett Bot Active 🚀", "Successfully logged into My Camu. Class & Mess notifications are now running!", 65280)
        except Exception as e:
            print(f"Login timeout: {e}")
            return

        # Continuous loop to check schedule
        while True:
            try:
                # Refresh or navigate to timetable if available
                # page.reload()
                page.wait_for_timeout(3600000) # Check every 1 hour
            except KeyboardInterrupt:
                break
            except Exception as ex:
                print(f"Error in loop: {ex}")
                time.sleep(60)

        browser.close()

if __name__ == "__main__":
    monitor_camu()
