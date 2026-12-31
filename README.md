# Bennett University My Camu & Discord Notification Guide

To connect My Camu to Discord with automated reminders, here is how we will set it up step by step:

## Step 1: Create a Discord Webhook
1. Open your Discord server (or create a private server just for yourself).
2. Go to **Server Settings** > **Integrations** > **Webhooks**.
3. Click **New Webhook**, name it something like "Camu Bot", select the channel where you want your notifications to appear, and copy the **Webhook URL**.

## Step 2: Accessing My Camu Data
My Camu (the student portal used by Bennett University) is typically hosted at a specific subdomain or app portal (e.g., `bennett.camu.in` or via their mobile app backend). 
Because My Camu requires authentication (username/password or OTP), we have two ways to fetch your class and mess details:
- **Option A (Browser Automation / Selenium/Playwright):** A script logs into My Camu using your credentials, navigates to your Timetable and Mess Menu pages, extracts the text for the day, and closes.
- **Option B (API Token / Session Cookie):** If you inspect network requests in your browser while logged into My Camu, we can grab your session cookies or API bearer token so the script can instantly pull your timetable and menu as JSON without launching a full browser.

## Step 3: Automation & Reminders
Once we have the data-fetching script working, we can set up a background cron job or a scheduled script that runs:
- **Every morning:** Sends today's full schedule and mess menu to your Discord channel (which pushes a notification to your phone via the Discord app).
- **10 minutes before class:** Checks your timetable and sends a push reminder: *"You have [Class Name] in [Room/Building] in 10 minutes!"*

---
*To continue, let me know if you'd like to check your browser network requests for My Camu's API endpoints, or if we should write a Playwright login script first!*
