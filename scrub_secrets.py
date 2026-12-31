import os
import re

directory = r"C:\Users\rayquaza\bennett_camu"
webhook_pattern = re.compile(r'https://discord\.com/api/webhooks/\d+/[A-Za-z0-9_-]+')

for root, dirs, files in os.walk(directory):
    if ".git" in root:
        continue
    for file in files:
        if file.endswith(('.py', '.md', '.bat', '.json')):
            filepath = os.path.join(root, file)
            with open(filepath, 'r', encoding='utf-8', errors='ignore') as f:
                content = f.read()
            
            if webhook_pattern.search(content):
                print(f"Scrubbing webhook from: {file}")
                new_content = webhook_pattern.sub("YOUR_DISCORD_WEBHOOK_URL_HERE", content)
                with open(filepath, 'w', encoding='utf-8') as f:
                    f.write(new_content)

print("Scrubbing complete.")
