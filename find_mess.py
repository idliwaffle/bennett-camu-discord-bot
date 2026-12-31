import os
import time
from playwright.sync_api import sync_playwright

def inspect_camu_mess():
    user_data_dir = os.path.expanduser("~/.bennett_camu_profile")
    
    with sync_playwright() as p:
        print("Launching browser with saved session to locate Mess Menu in My Camu...")
        context = p.chromium.launch_persistent_context(
            user_data_dir=user_data_dir,
            headless=False,
            args=["--disable-blink-features=AutomationControlled"]
        )
        page = context.new_page()
        page.goto("https://student.bennetterp.camu.in/v2/profile")
        
        print("\n" + "="*60)
        print("INSTRUCTIONS FOR YOU:")
        print("1. Click around My Camu to find where the Hostel Mess Menu is located.")
        print("2. Leave the browser open once you find it.")
        print("3. We will extract the exact URL/selectors in the next step.")
        print("="*60 + "\n")
        
        try:
            time.sleep(300) # 5 minutes for you to navigate
        except KeyboardInterrupt:
            pass
            
        context.close()

if __name__ == "__main__":
    inspect_camu_mess()
