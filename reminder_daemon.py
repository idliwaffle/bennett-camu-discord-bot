import os
import json
from datetime import datetime, timezone
from pipeline_store import load_daily_data
from pipeline_notify import send_discord

def check_reminders():
    data = load_daily_data()
    if not data:
        print("No daily data loaded.")
        return
    
    current_time_str = datetime.now().strftime("%I:%M %p")
    print(f"Checking reminders for current time: {current_time_str}")
    
    # In a full production script, you would parse class times and alert 10-15 mins prior.
    # For now, we can check meal times or trigger test pings.

if __name__ == "__main__":
    check_reminders()
