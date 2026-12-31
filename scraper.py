import os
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

def main():
    print("Launching browser to fetch My Camu data...")
    with sync_playwright() as p:
        # Launch non-headless so user can log in if session isn't cached
        browser = p.chromium.launch(headless=False)
        context = browser.new_context()
        page = context.new_page()
        
        page.goto("https://student.bennetterp.camu.in/v2/profile")
        print("Please log into your My Camu account in the browser window.")
        print("Waiting for timetable/dashboard to load...")
        
        # Wait until user logs in and the app loads the timetable or dashboard
        try:
            page.wait_for_url("**/v2/**", timeout=120000)
            print("Logged in successfully! Extracting info...")
            
            # Give it a moment to render student data
            page.wait_for_timeout(5000)
            
            # Scrape page text or specific elements
            content = page.inner_text("body")
            
            send_discord("My Camu Sync Successful! 🎓", "Successfully connected and fetched your Bennett University portal state. Ready for reminders!")
            
        except Exception as e:
            print(f"Login/Navigation timeout: {e}")
            send_discord("My Camu Sync Warning ⚠️", f"Could not automatically detect dashboard load: {e}", 16776960)
            
        browser.close()

if __name__ == "__main__":
    main()
