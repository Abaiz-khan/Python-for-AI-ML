import requests
from datetime import datetime,timedelta

#calculate dates
today = datetime.now()
week_ago  = today - timedelta(days=7)

#formate dates for API (yy-mm-dd) API wants dates like this
start_date = week_ago.strftime("%Y-%m-%d")
end_date = today.strftime("%Y-%m-%d")

# get paris weather for past week
url = f"https://api.open-meteo.com/v1/forecast?latitude=36.14349650443659&longitude=74.4961546093444&start_date={start_date}&end_date={end_date}&daily=temperature_2m_max,temperature_2m_min"

response = requests.get(url)
data = response.json()
print(data)

import pandas as pd

# Extract the daily data
daily_data = data['daily']

# Create a DataFrame (rows and colums)
df = pd.DataFrame({
    'date': daily_data['time'],
    'max_temp': daily_data['temperature_2m_max'],
    'min_temp': daily_data['temperature_2m_min']
})

# Convert date strings to datetime ( because when we are using jsons while working with data it is treated as string)
df['date'] = pd.to_datetime(df['date'])

print(df)

warmest_day = df["max_temp"].max()

print(f"warmest: {warmest_day}°C")

coldest_day = df["min_temp"].min()
print(f"coldest: {coldest_day}°C")
