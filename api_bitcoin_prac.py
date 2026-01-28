import requests
import pandas as pd
from datetime import datetime,timedelta

#calculate dates
today = datetime.now()
week_ago  = today - timedelta(days=7)

# convert to mili seconds API wants dates like this
start_ms = int(week_ago.timestamp() * 1000)  # * 1000 to convert to milliseconds
end_ms = int(today.timestamp() * 1000)    

#formate dates for print
start_date = week_ago.strftime("%Y-%m-%d")
end_date = today.strftime("%Y-%m-%d")

# we need a free api to get the price of bitcoin
url = "https://api.binance.com/api/v3/klines"
params = {
    "symbol": "BTCUSDT",
    "interval": "1d",        # 1 day candles
    "startTime": start_ms,
    "endTime": end_ms
}

response = requests.get(url, params=params)
data = response.json()
print(data)
print(len(data))

# because binance api provides 12 keys and we need the first 4 only
cleaned_data = [
    [row[0], float(row[1]), float(row[2]), float(row[3])] for row in data
]

df = pd.DataFrame.from_records(cleaned_data, columns=[
    "open_time", "open", "high", "low"
])

print(df)

highest_value = df["high"].max()
lowest_value = df["low"].min()

print(f"the data is from {start_date} to {end_date}")
print(f"highest value of the bitcoin is { highest_value} USDT")
print(f"lowest value of the bitcoin is { lowest_value} USDT")
