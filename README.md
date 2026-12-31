# Bennett University My Camu & Mess Discord Bot 🎓🍽️

An automated notification pipeline built for Bennett University students to fetch daily class timetables and hostel mess menus from **My Camu** and push clean morning digests & reminders directly to **Discord** (and your phone via the Discord mobile app).

---

## ✨ Features
- **🌙 Midnight Digest & Daily Drop:** Automatically runs every night at 12:05 AM to fetch the next day's class schedule and mess menu.
- **🛡️ Anti-Bot & Session Persistence:** Uses Playwright with a persistent browser session profile to bypass portal login walls safely without requiring credentials to be hardcoded.
- **📱 Phone Push Notifications:** Routes all digests straight to a Discord Webhook, which triggers native push alerts on your phone.
- **🔄 Fallback Cache Storage:** Automatically caches daily data locally (`today.json`) to prevent silent failures if offline or if the portal is temporarily unreachable.

---

## 📂 Project Structure (What Every File Does)

| File | Description |
| :--- | :--- |
| `auto_scraper.py` | Headless browser automation script that logs into My Camu using your saved session, scrapes your classes & mess menu, and triggers the Discord notification. |
| `midnight_runner.py` | Orchestrator script for the 12:05 AM drop. Compiles the daily dataset and formats the Discord rich embed message. |
| `pipeline_store.py` | Manages local JSON data storage (`today.json`), ensuring robust fallback data if offline. |
| `pipeline_notify.py` | Handles formatting and sending alerts to your Discord webhook channel. |
| `login_setup.py` | Interactive helper script run **once** to log into My Camu manually and save your authentication session cookies. |
| `run_auto_scraper.bat` | Batch execution wrapper used by Windows Task Scheduler to run the automated scraper silently. |
| `PROJECT.md` | Detailed system specifications and architecture notes. |
| `README.md` | You are reading it! Full setup and installation guide. |

---

## ⚙️ How It Was Built & Method
This pipeline was engineered using **Python**, **Playwright (Chromium)** for browser automation and session handling, **Requests** for Discord webhook integration, and **Windows Task Scheduler** for time-based automation. 

To bypass strict client-side portal restrictions (such as DevTools restrictions and SSO login walls), the bot leverages **persistent browser user profiles**. This stores your authenticated session cookies locally after a single manual login, allowing future headless runs to seamlessly access your student portal without re-authentication or breaking security policies.

---

## 🚀 Setup & Installation Guide

### Prerequisites
- Python 3.10+ installed on Windows.
- A Discord server and a Webhook URL (`Server Settings > Integrations > Webhooks`).

### Step 1: Clone the Repository
```bash
git clone https://github.com/idliwaffle/bennett-camu-discord-bot.git
cd bennett-camu-discord-bot
```

### Step 2: Install Dependencies
```bash
pip install playwright requests
playwright install chromium
```

### Step 3: Configure Your Discord Webhook
Open `pipeline_notify.py` and `auto_scraper.py`, and replace `YOUR_DISCORD_WEBHOOK_URL_HERE` with your actual Discord Webhook URL.

### Step 4: Save Your Login Session (One-Time Setup)
Run the login helper to securely cache your My Camu session:
```bash
python login_setup.py
```
*A browser window will open. Log into your My Camu student profile manually. Once loaded, your session is saved locally.*

### Step 5: Automate via Windows Task Scheduler
1. Open **Task Scheduler** (`taskschd.msc`).
2. Click **Create Basic Task...** on the right.
3. Name it `BennettCamuAutoDrop`, choose **Daily**, and set the time to **12:05:00 AM**.
4. Choose **Start a program**, and point it to:
   - **Program/script:** `C:\Users\your_username\bennett-camu-discord-bot\run_auto_scraper.bat`
   - **Start in:** `C:\Users\your_username\bennett-camu-discord-bot`
5. Finish the wizard! *(Tip: Check "Wake the computer to run this task" under task properties if your PC sleeps at night).*
