import os
import time
from playwright.sync_api import sync_playwright

def launch_persistent():
    # Store browser profile in user directory so login session persists across runs
    user_data_dir = os.path.expanduser("~/.bennett_camu_profile")
    
    with sync_playwright() as p:
        print("Launching browser with persistent session...")
        context = p.chromium.launch_persistent_context(
            user_data_dir=user_data_dir,
            headless=False,
            args=[
                "--disable-blink-features=AutomationControlled",
                "--no-sandbox"
            ],
            ignore_default_args=["--enable-automation"]
        )
        
        page = context.new_page()
        page.goto("https://student.bennetterp.camu.in/v2/profile")
        
        print("\n" + "="*50)
        print("INSTRUCTIONS:")
        print("1. Log in manually in this browser window if prompted.")
        print("2. Once you are logged in, your session is saved automatically.")
        print("3. You can close this window when done.")
        print("="*50 + "\n")
        
        try:
            # Keep open for 5 minutes for manual login
            time.sleep(300)
        except KeyboardInterrupt:
            pass
        
        context.close()

if __name__ == "__main__":
    launch_persistent()
