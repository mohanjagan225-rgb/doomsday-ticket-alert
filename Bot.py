
import os
import urllib.request
import urllib.parse
import json
import time

TOKEN = os.environ["BOT_TOKEN"]
CHAT_ID = os.environ["CHAT_ID"]

url = f"https://api.telegram.org/bot{TOKEN}/sendMessage"

data = urllib.parse.urlencode({
    "chat_id": CHAT_ID,
    "text": "Doomsday Alert Bot is connected! Telegram test successful."
}).encode()

request = urllib.request.Request(url, data=data)

with urllib.request.urlopen(request) as response:
    result = json.loads(response.read().decode())

if not result.get("ok"):
    raise RuntimeError("Telegram message failed")

print("Telegram test message sent successfully!")

while True:
    time.sleep(3600)
