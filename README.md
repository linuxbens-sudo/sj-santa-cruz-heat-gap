# San Jose and Santa Cruz Heat Gap

An analysis of 20 years of weather data to see how much hotter San Jose runs than coastal Santa Cruz, and whether that gap is growing.

## Research Question

By how many degrees has San Jose run hotter than coastal Santa Cruz, and has that gap widened over the past 20 years?

## Data Source

This project uses Open-Meteo's historical weather API, which provides reanalysis weather data going back to 1940. For this project, I pulled daily maximum temperatures for 2006-2026 at two locations: downtown San Jose (37.33548, -121.89303) and coastal Santa Cruz (36.9741, -122.0308). I explicitly pinned the model to ERA5 for the full date range, since Open-Meteo's default "best match" setting silently switches to a different, higher-resolution model starting in 2017 — without pinning a single model, that switch creates an artificial jump in the data that isn't real weather change.

## Method

1. Pulled daily maximum temperatures for San Jose and Santa Cruz from 2006 to 2026 using the Open-Meteo API.
2. Merged the two datasets by date, using a `how="left"` join so that every San Jose date is kept even if Santa Cruz is missing data for that day, rather than silently dropping rows.
3. Computed a `gap` column: San Jose minus Santa Cruz.
4. Filtered to summer months (June-August) to isolate the heat gap specifically in the season where the coastal-cooling effect from Santa Cruz is strongest — in winter, the two cities run much closer together.
5. Split the summer data into two time periods, 2006-2015 vs. 2016-2026, to check whether the gap grew.

## Findings

**Overall (year-round):** San Jose runs about 10.5°F hotter than Santa Cruz on average.

**Summer only (June-August):** The gap grows to about 16.8°F — because the coastal cooling effect from Santa Cruz is much stronger in summer, while in winter the two cities run much closer together.

![Yearly summer gap over time](yearly_gap.png)

The yearly breakdown is noisy, with no clear overall trend — summer gaps averaged about 16.5°F in 2006-2015 versus 17.2°F in 2016-2026. One standout: 2024 spiked to about 19.2°F, well above every other year, likely driven by an unusually hot summer that year rather than a lasting shift.

![Year-round vs summer comparison](year_vs_summer_gap.png)

![Before vs after comparison](before_after_gap.png)

**Day-to-day spread:** Most days fall somewhere between 0°F and 18°F, with the single most common range being about 4-7°F warmer in San Jose. A small number of days actually show Santa Cruz running hotter than San Jose, and a handful of extreme days push past 25°F, likely heat-wave days where San Jose spiked while the coast stayed cool.

![Daily gap distribution](daily_gap_histogram.png)

## Conclusions

San Jose runs about 10°F hotter than coastal Santa Cruz on average, and nearly 16°F hotter during summer months specifically. I expected this gap to widen over the past 20 years given how much climate change gets discussed, but the data showed almost no change between 2006-2015 and 2016-2026 — the yearly numbers mostly just fluctuated up and down, with a notable spike in 2024, rather than trending in a clear direction. While building the before/after comparison, I initially got a result that looked like the gap had shrunk sharply after 2016. When I broke it down year by year instead of just two averages, I found a clean, sudden jump exactly between 2016 and 2017 — not a gradual shift, which real weather trends don't produce. That led me to check Open-Meteo's documentation, where I found their historical archive silently switches to a different, higher-resolution weather model starting in 2017 unless you explicitly pin one model for the whole date range. Fixing that (forcing `era5` across the entire series) made the artificial jump disappear and gave me numbers I actually trust. If I extended this project, I'd want to check whether this same San Jose-style inland/coastal gap shows up elsewhere in California, to see if it's a general pattern or something specific to this particular pair of cities.

## How to Run

This project uses `requests`, `pandas`, and `matplotlib`.

Install the libraries:
```
pip install requests pandas matplotlib
```

Run the script:
```
python sj_heat_gap.py
```

Running the script re-fetches the data live from Open-Meteo (takes a few seconds) and regenerates the CSVs and all four charts. If you just want to see the results, the charts are already included in this repo — no need to run anything.
