import os
import requests
from twilio.rest import Client
from dotenv import load_dotenv

load_dotenv()

TWILIO_SID = os.getenv("TWILIO_SID")
TWILIO_AUTH = os.getenv("TWILIO_AUTH")
NEWS_API_KEY = os.getenv("NEWS_API_KEY")
ALPHA_API_KEY = os.getenv("ALPHA_API_KEY")

FROM_NUMBER = os.getenv("FROM_NUMBER")
TO_NUMBER = os.getenv("TO_NUMBER")

STOCK = "RELIANCE.BSE"
COMPANY = "Reliance"


def get_news():
    url = (
        f"https://newsapi.org/v2/everything?"
        f"qInTitle={COMPANY}&language=en&sortBy=popularity&apiKey={NEWS_API_KEY}"
    )
    response = requests.get(url)
    data = response.json()
    return data.get("articles", [])[:3]


def get_stock_data():
    url = (
        f"https://www.alphavantage.co/query?"
        f"function=TIME_SERIES_DAILY&symbol={STOCK}&apikey={ALPHA_API_KEY}"
    )
    response = requests.get(url)
    data = response.json()

    time_series = data["Time Series (Daily)"]
    dates = sorted(time_series.keys(), reverse=True)

    latest_close = float(time_series[dates[0]]["4. close"])
    prev_close = float(time_series[dates[1]]["4. close"])

    return latest_close, prev_close


def send_sms(message_body):
    client = Client(TWILIO_SID, TWILIO_AUTH)
    client.messages.create(
        body=message_body,
        from_=FROM_NUMBER,
        to=TO_NUMBER
    )


def main():
    latest, previous = get_stock_data()

    difference = latest - previous
    percentage_difference = (difference / previous) * 100
    direction = "🔺" if difference > 0 else "🔻"

    # Only send if change is significant (example: >2%)
    if abs(percentage_difference) > 2:
        articles = get_news()

        for article in articles:
            message = (
                f"{STOCK} {direction}{abs(percentage_difference):.2f}%\n"
                f"{article['title']}\n{article['url']}"
            )
            send_sms(message)


if __name__ == "__main__":
    main()