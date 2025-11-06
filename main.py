from twilio.rest import Client
import requests
import datetime

STOCK_URL = 'https://www.alphavantage.co/query?function=TIME_SERIES_DAILY&symbol=IBM&interval=5min&apikey=APIKEY'
NEWS_URL = 'https://newsapi.org/v2/everything'
API_KEY = 'APIKEY'
account_sid = 'ASID'
auth_token = 'TOKEN'

## STEP 1: Use https://www.alphavantage.co
# When STOCK price increase/decreases by 5% between yesterday and the day before yesterday then print("Get News").
# replace the "demo" apikey below with your own key from https://www.alphavantage.co/support/#api-key
r = requests.get(STOCK_URL)
data = r.json()
today = datetime.date.today()
yesterday = str(today - datetime.timedelta(days=1))
day_before = str(today - datetime.timedelta(days=2))
print(data['Time Series (Daily)'][yesterday])
day_close = float(data['Time Series (Daily)'][yesterday]['4. close'])
day_before_close = float(data['Time Series (Daily)'][day_before]['4. close'])
day_dif = round(((day_close - day_before_close) / day_before_close) * 100, 2)
if day_dif >= 0:
    dif = "🟢"
else:
    dif = "🔴"
dif += str(day_dif)
dif += "%"
## STEP 2: Use https://newsapi.org
# Instead of printing ("Get News"), actually get the first 3 news pieces for the COMPANY_NAME.
params = {
    'q': 'ibm',
    'from': yesterday,
    'sortBy': 'popularity',
    'apiKey': API_KEY,
    'language': 'en'
}
req = requests.get(NEWS_URL, params=params)
data_news = req.json()
first_article = data_news['articles'][0]
second_article = data_news['articles'][1]
third_article = data_news['articles'][2]

print(first_article['author'])
print(second_article['author'])
print(third_article['author'])
print(first_article['title'])
print(second_article['title'])
print(third_article['title'])
print(first_article['url'])
print(second_article['url'])
print(third_article['url'])

## STEP 3: Use https://www.twilio.com
# Send a seperate message with the percentage change and each article's title and description to your phone number.
client = Client(account_sid, auth_token)

message = client.messages.create(
    body=f'Stock ALERT: IBM {dif}\n\nArticle 1: {first_article["title"]}, {first_article["url"]}\n\nArticle 2: {second_article["title"]}, {second_article["url"]}\n\nArticle 3:{third_article["title"]}, {third_article["url"]}',
    from_='whatsapp:NUMBER',
    to='whatsapp:NUMBER'
)
#Optional: Format the SMS message like this:
"""
TSLA: 🔺2%
Headline: Were Hedge Funds Right About Piling Into Tesla Inc. (TSLA)?. 
Brief: We at Insider Monkey have gone over 821 13F filings that hedge funds and prominent investors are required to file by the SEC The 13F filings show the funds' and investors' portfolio positions as of March 31st, near the height of the coronavirus market crash.
or
"TSLA: 🔻5%
Headline: Were Hedge Funds Right About Piling Into Tesla Inc. (TSLA)?. 
Brief: We at Insider Monkey have gone over 821 13F filings that hedge funds and prominent investors are required to file by the SEC The 13F filings show the funds' and investors' portfolio positions as of March 31st, near the height of the coronavirus market crash.
"""

