from datetime import datetime, timedelta

import matplotlib.pyplot as plt
import pandas as pd
import requests

# 1. Get weather data
today = datetime.now()
week_ago = today - timedelta(days=7)
start_date = week_ago.strftime("%Y-%m-%d")
end_date = today.strftime("%Y-%m-%d")

url = f"https://api.open-meteo.com/v1/forecast?latitude=23.81&longitude=90.41&start_date={start_date}&end_date={end_date}&daily=temperature_2m_max,temperature_2m_min"
response = requests.get(url)
data = response.json()

# 2. Process with pandas
df = pd.DataFrame(
    {
        "date": pd.to_datetime(data["daily"]["time"]),
        "max_temp": data["daily"]["temperature_2m_max"],
        "min_temp": data["daily"]["temperature_2m_min"],
    }
)

# 3. Calculate average
df["avg_temp"] = (df["max_temp"] + df["min_temp"]) / 2

# 4. Create visualization
plt.figure(figsize=(10, 6))
plt.plot(df["date"], df["max_temp"], label="Max")
plt.plot(df["date"], df["min_temp"], label="Min")
plt.plot(df["date"], df["avg_temp"], label="Average")

plt.xlabel("Date")
plt.ylabel("Temperature (°C)")
plt.title("Dhaka Weather - Past Week")
plt.legend()
plt.grid(True, alpha=0.3)
plt.xticks(rotation=45)
plt.tight_layout()

# 5. Save everything
"""
os.makedirs('data', exist_ok=True)

temp_data_csv_path = f"data/dhaka_weather_{start_date}_to_{end_date}"

plt.savefig(f'{temp_data_csv_path}.png')
df.to_csv(f'{temp_data_csv_path}.csv', index=False)

"""
print(f"Average temperature: {df['avg_temp'].mean():.1f}°C")
print("Files saved in 'data' folder")
