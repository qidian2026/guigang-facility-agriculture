import numpy as np
import pandas as pd

np.random.seed(42)

dates = pd.date_range("2023-01-01", "2024-12-31", freq="D")
n = len(dates)

day_of_year = np.array([d.timetuple().tm_yday for d in dates])
season_temp = 15 * np.sin((day_of_year - 80) * 2 * np.pi / 365) + 25

temp_noise = np.random.normal(0, 3, n)
temp_walk = np.cumsum(np.random.normal(0, 0.5, n))
temp_walk = temp_walk - temp_walk[0]

temp = season_temp + temp_noise + temp_walk * 0.3
temp = np.clip(temp, 5, 38)

season_hum = 10 * np.sin((day_of_year - 80) * 2 * np.pi / 365 + np.pi) + 77
hum_noise = np.random.normal(0, 5, n)
hum = season_hum + hum_noise
hum = np.clip(hum, 60, 95)

df = pd.DataFrame({
    "date": dates,
    "temperature": np.round(temp, 1),
    "humidity": np.round(hum, 1),
})

df.to_csv("C:\\Users\\19\\Desktop\\guigang-facility-agriculture\\data.csv", index=False, encoding="utf-8-sig")
print(f"Saved {len(df)} rows to data.csv")
print(df.head())
print(f"\nTemp range: {df['temperature'].min():.1f} - {df['temperature'].max():.1f}°C")
print(f"Humidity range: {df['humidity'].min():.1f} - {df['humidity'].max():.1f}%")
