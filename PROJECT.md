# Bennett University My Camu to Discord Notification Pipeline

An automated notification bridge that fetches your daily class schedule from My Camu and hostel mess menus, then pushes a midnight digest and reminders to your phone via Discord.

## Project Structure
- `auto_scraper.py`: Headless browser scraper using Playwright and persistent sessions.
- `midnight_runner.py`: Compiles daily data and sends the Discord embed.
- `run_auto_scraper.bat`: Batch wrapper for automated execution.
- `pipeline_store.py`: Local JSON data store for schedules and mess menus.

## Setup
1. Install dependencies:
   ```bash
   pip install playwright requests
   playwright install chromium
   ```
2. Configure your Discord Webhook URL in the scripts.
3. Run session setup once:
   ```bash
   python login_setup.py
   ```
4. Schedule `run_auto_scraper.bat` in Windows Task Scheduler for daily execution at 12:05 AM.
