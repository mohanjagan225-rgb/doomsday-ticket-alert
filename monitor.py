
import os
import requests
from bs4 import BeautifulSoup

URL = "https://www.district.in/movies/rakki-rgb-laser-4k-ambattur-CD1042635"

response = requests.get(
    URL,
    headers={"User-Agent": "Mozilla/5.0"},
    timeout=30
)
response.raise_for_status()

soup = BeautifulSoup(response.text, "html.parser")
page_text = soup.get_text(" ", strip=True)

# Ignore FAQ text, which can mention unrelated cities and movies.
listing = page_text.split("Frequently Asked Questions")[0]

if "Avengers: Doomsday" not in listing:
    print("No Doomsday booking found at Rakki Ambattur.")
    raise SystemExit(0)

# GitHub Actions will preserve this marker between checks.
if os.path.exists(".alerted"):
    print("Alert was already sent.")
    raise SystemExit(0)

telegram_url = (
    "https://api.telegram.org/bot"
    + os.environ["BOT_TOKEN"]
    + "/sendMessage"
)

message = (
    "🎬 DOOMSDAY TICKETS MAY BE OPEN!\n"
    "Rakki Cinemas, Ambattur\n"
    "Open District now:\n" + URL
)

result = requests.post(
    telegram_url,
    data={
        "chat_id": os.environ["CHAT_ID"],
        "text": message
    },
    timeout=30
)
result.raise_for_status()

with open(".alerted", "w") as f:
    f.write("sent")

print("Telegram alert sent!")
