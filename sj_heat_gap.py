import requests
import pandas as pd
import matplotlib.pyplot as plt

#Research question: By how many degrees has San Jose run hotter than coastal Santa Cruz, and has that gap widened over the past 20 years?

url = "https://archive-api.open-meteo.com/v1/archive"
san_jose_params = {
    "latitude": 37.33548,       # san_jose 
    "longitude": -121.89303,
    "start_date": "2006-01-01",
    "end_date": "2026-12-18",
    "daily": "temperature_2m_max",
    "timezone": "America/Los_Angeles",
    "models": "era5",  # forces a consistent model across the full date range — without this, Open-Meteo switches models in 2017 and creates a fake trend
    "temperature_unit": "fahrenheit"
}

response = requests.get(url, params=san_jose_params)
data = response.json()

san_jose = pd.DataFrame({
    "date": data["daily"]["time"],
    "temp_max": data["daily"]["temperature_2m_max"]
})
san_jose["date"] = pd.to_datetime(san_jose["date"])

santa_cruz_params = {
    "latitude": 36.9741,    # coastal Santa Cruz
    "longitude": -122.0308,
    "start_date": "2006-01-01",
    "end_date": "2026-12-18",
    "daily": "temperature_2m_max",
    "timezone": "America/Los_Angeles",
    "models": "era5",    # forces a consistent model across the full date range — without this, Open-Meteo switches models in 2017 and creates a fake trend
    "temperature_unit": "fahrenheit"
}

response = requests.get(url, params = santa_cruz_params)
data = response.json()

santa_cruz = pd.DataFrame({
    "date": data["daily"]["time"],
    "temp_max": data["daily"]["temperature_2m_max"]
})

santa_cruz["date"] = pd.to_datetime(santa_cruz["date"])


san_jose.to_csv("san_jose.csv", index=False)
santa_cruz.to_csv("santa_cruz.csv", index=False)
merged = pd.merge(san_jose, santa_cruz, on = "date", how = "left", suffixes = ('_San_Jose', '_Santa_Cruz'))
merged['gap'] = merged['temp_max_San_Jose'] - merged['temp_max_Santa_Cruz']
print(f"Difference in temperature between San Jose and Santa Cruz overall: {merged['gap'].mean()}")
print("")
summer_only = merged[(merged['date'].dt.month == 6) | (merged['date'].dt.month == 7) | (merged['date'].dt.month == 8)]
print(f"Difference in temperature between San Jose and Santa Cruz only in the summers: {summer_only['gap'].mean()}")
print("")
summer_before = summer_only[(summer_only['date'].dt.year >= 2006) & (summer_only['date'].dt.year <= 2015)]
summer_after = summer_only[(summer_only['date'].dt.year >= 2016) & (summer_only['date'].dt.year <= 2026)]
print(f"Means of summer only months of before (2006 - 2015) vs after (2016-2026)")
print(f"Before {summer_before['gap'].mean()}.  After {summer_after['gap'].mean()}")
yearly_gap = summer_only.groupby(summer_only['date'].dt.year)['gap'].mean()

plt.figure(figsize=(12, 4.5))
plt.plot(yearly_gap.index, yearly_gap.values)
plt.title("Yearly summer only temperature gap change over the years")
plt.xlabel("Year")
plt.ylabel("Temperature gap (°F, San Jose - Santa Cruz)")
plt.grid()
plt.xticks(range(2006, 2027), rotation=45, ha="right")
plt.tight_layout()
plt.savefig("yearly_gap.png", bbox_inches="tight")
plt.close()

plt.figure()
labels = ["Year round", "Summer only"]
values = [merged['gap'].mean(), summer_only['gap'].mean()]
plt.bar(labels, values)
plt.title("Year round vs Summer only temperature gaps average between San Jose and Santa Cruz")
plt.xlabel("Comparison")
plt.ylabel("Average temperature gap (°F, San Jose - Santa Cruz)")
plt.grid()
plt.tight_layout()
plt.savefig("year_vs_summer_gap.png", bbox_inches='tight')
plt.close()

plt.figure()
labels = ["2006-2015", "2016-2026"]
values = [summer_before['gap'].mean(), summer_after['gap'].mean()]
plt.bar(labels, values)
plt.title("Summer temperature gap: before vs. after")
plt.xlabel("Time period")
plt.ylabel("Average summer temperature gap (°F, San Jose - Santa Cruz)")
plt.grid()
plt.tight_layout()
plt.savefig("before_after_gap.png", bbox_inches='tight')
plt.close()

plt.figure()
plt.hist(merged['gap'])
plt.title("Daily temperature gap values between San Jose and Santa Cruz over the years 2006 - 2026")
plt.xlabel("Temperature gap (°F, San Jose - Santa Cruz)")
plt.ylabel("Frequency")
plt.grid()
plt.tight_layout()
plt.savefig("daily_gap_histogram.png", bbox_inches='tight')
plt.close()