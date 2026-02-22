# 📈 Stock Price Alert System (SMS + News)

A Python-based automation tool that monitors stock price changes and sends real-time SMS alerts with relevant news articles using Twilio.

---

## 🚀 Overview

This project tracks the daily closing price of a selected stock and detects significant percentage changes between consecutive trading days.

If the price movement exceeds a defined threshold, the system:

1. Fetches the latest news related to the company
2. Sends SMS alerts with stock movement and news links

---

## ⚙️ How It Works

### 📊 Step 1: Fetch Stock Data

* Uses **Alpha Vantage API** to retrieve daily stock prices
* Compares:

  * Latest closing price
  * Previous closing price

### 📉 Step 2: Calculate Change

* Computes:

  * Absolute price difference
  * Percentage change

### 📲 Step 3: Trigger Condition

* SMS is sent **only if percentage change exceeds a threshold** (default: `> 2%`)

### 📰 Step 4: Fetch News

* Uses **NewsAPI** to get top 3 relevant articles about the company

### 📩 Step 5: Send SMS

* Sends formatted alerts using **Twilio API**

---

## 📬 Example SMS

```
RELIANCE.BSE 🔺3.45%
Reliance shares surge after strong earnings report
https://news-link.com/article
```

---

## 🔌 APIs Used

### 1. Alpha Vantage API

* 📊 Provides stock market data
* Endpoint used: `TIME_SERIES_DAILY`
* Website: https://www.alphavantage.co/

### 2. NewsAPI

* 📰 Fetches latest news articles
* Endpoint used: `/v2/everything`
* Website: https://newsapi.org/

### 3. Twilio API

* 📩 Sends SMS notifications
* Website: https://www.twilio.com/

---

## 🛠 Tech Stack

* Python 3
* requests
* twilio
* python-dotenv

---

## 📁 Project Structure

```
stock-alert/
│── main.py
│── .env
│── .gitignore
│── requirements.txt
│── README.md
```

---

## 🔐 Environment Variables

Create a `.env` file and add:

```
TWILIO_SID=your_twilio_sid
TWILIO_AUTH=your_twilio_auth
NEWS_API_KEY=your_news_api_key
ALPHA_API_KEY=your_alpha_api_key
FROM_NUMBER=your_twilio_number
TO_NUMBER=your_personal_number
```

⚠️ **Important:** Never upload `.env` to GitHub.

---

## ▶️ Installation & Setup

### 1. Clone Repository

```
git clone https://github.com/yourusername/stock-alert.git
cd stock-alert
```

### 2. Install Dependencies

```
pip install -r requirements.txt
```

### 3. Run the Script

```
python main.py
```

---

## 🎯 Customization

You can modify:

* `STOCK` → Change stock symbol (e.g., `AAPL`, `TSLA`, `RELIANCE.BSE`)
* `COMPANY` → Company name for news search
* Threshold → Change trigger condition:

  ```python
  if abs(percentage_difference) > 2:
  ```

---

## ⚠️ Limitations

* Free APIs may have **rate limits**
* Stock data may have **slight delays**
* News relevance depends on API results

---

## 💡 Future Improvements

* 📊 Add dashboard (Flask / React)
* 🤖 Telegram / WhatsApp alerts (instead of SMS)
* ⏱ Schedule with cron jobs
* 📈 Track multiple stocks
* ☁️ Deploy on cloud (AWS / Render)

---

## 👨‍💻 Author

**Shivam Malvankar**

---

## ⭐ Support

If you found this useful:

* ⭐ Star the repo
* 🍴 Fork it
* 🛠 Contribute improvements

---
