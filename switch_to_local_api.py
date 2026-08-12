import os
import sys
import requests

token = os.environ.get("TG_BOT_TOKEN")
if not token:
    raise SystemExit("Нет TG_BOT_TOKEN")

url = f"https://api.telegram.org/bot{token}/logOut"
r = requests.post(url, timeout=30)
print("HTTP", r.status_code)
print(r.text)

if not r.ok:
    sys.exit(1)

print("\nГотово. Теперь запускай бота через свой Local Bot API server.")
