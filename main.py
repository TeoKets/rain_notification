from http import client
import requests
from dotenv import load_dotenv
import os
from datetime import datetime, timezone
from twilio.rest import Client

try:
    load_dotenv()
except:
    print("no env")
latitude = os.getenv("LAT")
longitude = os.getenv("LONG")
account_sid = os.getenv("ACCOUNT_SID")
auth_token = os.getenv("AUTH_TOKEN")

print(account_sid)
print(auth_token)
the_client = Client(account_sid, auth_token)

now = datetime.now()
url = "https://api.open-meteo.com/v1/forecast"


params = {
    "latitude": latitude,
    "longitude": longitude,
    "hourly": "precipitation",
    "forecast_hours": 4,
}

response = requests.get(url, params=params)
response.status_code
rain_check_data = response.json()["hourly"]["precipitation"]

will_rain = False
for i in rain_check_data:
    if i != 0:
        will_rain = True


if will_rain:
    the_client.messages.create(
        from_="whatsapp:+14155238886",
        body="the clothes are under attack... RAIN IS COMING",
        to="whatsapp:+306978461970",
    )
