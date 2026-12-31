import os
import json
from datetime import datetime, timezone
from pipeline_notify import send_discord
from pipeline_store import load_daily_data, save_daily_data, TODAY_FILE

def run_midnight_ingest():
    print("Running 12:05 AM Midnight Ingest...")
    
    # 1. Attempt to fetch/parse fresh daily data (fallback to cached data if offline)
    data = load_daily_data()
    
    if not data:
        # Default fallback structure if no data ingested yet
        data = {
            "date": datetime.now().strftime("%Y-%m-%d"),
            "classes": [
                {"time": "09:00 AM", "name": "Check My Camu / Fallback Schedule", "room": "TBD"}
            ],
            "mess": {
                "breakfast": "Check hostel notice / update menu.json",
                "lunch": "Check hostel notice / update menu.json",
                "snacks": "Check hostel notice / update menu.json",
                "dinner": "Check hostel notice / update menu.json"
            }
        }
        save_daily_data(data)
    
    # 2. Format 12:05 AM drop summary
    classes_str = "\n".join([f"• **{c['time']}** - {c['name']} ({c['room']})" for c in data['classes']])
    mess_str = (
        f"🍳 **Breakfast:** {data['mess']['breakfast']}\n"
        f"🍛 **Lunch:** {data['mess']['lunch']}\n"
        f"☕ **Snacks:** {data['mess']['snacks']}\n"
        f"🌙 **Dinner:** {data['mess']['dinner']}"
    )
    
    desc = f"📅 **Date:** {data['date']}\n\n**📚 Today's Classes:**\n{classes_str}\n\n**🍽️ Mess Menu:**\n{mess_str}"
    send_discord("🌙 Midnight Digest & Daily Drop", desc, 3447003)

if __name__ == "__main__":
    run_midnight_ingest()
