# Chapter 16: Downloading Data

## Overview
This chapter teaches you to pull real-world datasets off the internet and turn them into meaningful visualizations. You work with two common data formats — CSV (comma-separated values) and GeoJSON (a JSON-based format for geographic data) — and use Python's standard-library `csv` and `json` modules alongside Matplotlib and Plotly. The skills here are the foundation for analyzing almost any public dataset you can download.

## Key Concepts
- **CSV files** — Plain text where values are separated by commas. Hard for humans to scan, but fast and reliable for programs to parse. Each line is one record; the first line is usually a header row naming the columns.
- **`csv` module** — Part of the standard library. `csv.reader(lines)` builds a reader object that hands back one row at a time as a list of strings.
- **Reader object / `next()`** — The reader remembers its position. Calling `next(reader)` returns the next line, so calling it once consumes the header row and later loops start at the first data row.
- **`enumerate()`** — Loops over a list returning both the index and value, which is how you discover which column number holds the data you want.
- **`datetime.strptime()`** — Converts a date string into a datetime object using a format string like `'%Y-%m-%d'`. Needed before dates can be plotted on an axis.
- **Date format codes** — `%Y` four-digit year, `%y` two-digit year, `%m` numeric month, `%d` day, `%B` month name, `%A` weekday name, `%H` 24-hour hour, `%I` 12-hour hour, `%p` AM/PM, `%M` minutes, `%S` seconds.
- **`fig.autofmt_xdate()`** — Rotates date labels diagonally so they don't overlap on the x-axis.
- **Multiple data series** — Call `ax.plot()` twice (once per series, with different colors) to show highs and lows on one chart.
- **`fill_between()`** — Shades the area between two y-series across a set of x-values, making the daily temperature range visually obvious.
- **`alpha`** — Transparency value from 0 (invisible) to 1 (fully opaque). Used to soften lines and shading.
- **Error checking with `try`/`except`/`else`** — Guards against missing or malformed values so one bad row doesn't crash the whole program.
- **GeoJSON** — A JSON dialect for geographic features. A top-level dict has `"metadata"` and `"features"`; each feature has `"properties"` (including `"mag"` and `"title"`) and `"geometry"` (with `"coordinates"`).
- **Coordinate order** — GeoJSON lists longitude first, then latitude (the mathematical x, y convention), even though people usually say latitude first.
- **`json.loads()` / `json.dumps()`** — Convert a JSON string to a Python object and back. The `indent` argument pretty-prints nested structures for easier reading.
- **Plotly Express `scatter_geo()`** — Overlays a scatter plot on a world map given latitude and longitude lists.
- **Marker sizing and coloring** — The `size` argument scales points by a data series; `color` plus `color_continuous_scale` maps a series onto a color gradient.
- **`hover_name`** — Supplies text shown when the viewer hovers over a point.

## Code Patterns

Reading a CSV header and locating columns:
```python
from pathlib import Path
import csv

path = Path('weather_data/sitka_weather_07-2021_simple.csv')
lines = path.read_text().splitlines()
reader = csv.reader(lines)
header_row = next(reader)
for index, column_header in enumerate(header_row):
    print(index, column_header)
```

Extracting dates and temperatures with error handling:
```python
dates, highs, lows = [], [], []
for row in reader:
    current_date = datetime.strptime(row[2], '%Y-%m-%d')
    try:
        high = int(row[3])
        low = int(row[4])
    except ValueError:
        print(f"Missing data for {current_date}")
    else:
        dates.append(current_date)
        highs.append(high)
        lows.append(low)
```

Plotting two series with shading:
```python
fig, ax = plt.subplots()
ax.plot(dates, highs, color='red', alpha=0.5)
ax.plot(dates, lows, color='blue', alpha=0.5)
ax.fill_between(dates, highs, lows, facecolor='blue', alpha=0.1)
fig.autofmt_xdate()
plt.show()
```

Loading GeoJSON and extracting fields:
```python
import json
contents = path.read_text()
all_eq_data = json.loads(contents)
all_eq_dicts = all_eq_data['features']
mag = eq_dict['properties']['mag']
lon = eq_dict['geometry']['coordinates'][0]
lat = eq_dict['geometry']['coordinates'][1]
```

Building a styled world map:
```python
import plotly.express as px
fig = px.scatter_geo(lat=lats, lon=lons, size=mags, title=title,
        color=mags, color_continuous_scale='Viridis',
        labels={'color': 'Magnitude'},
        projection='natural earth',
        hover_name=eq_titles)
fig.show()
```

## Important Details / Gotchas
- The header row must be consumed with `next()` before looping, otherwise the first data row will be the header and conversions like `int()` will fail.
- CSV values are always read as strings; convert with `int()` or `float()` before charting.
- Different stations ship different column layouts. Sitka has TMAX/TMIN at indexes 4 and 5; Death Valley has them at 3 and 4 — always re-check the headers when you switch files.
- Missing data appears as empty strings (`''`), which raise `ValueError` on `int()`. The `try`/`except`/`else` pattern prints a message and skips only the bad row.
- Handling bad data is open-ended: you can also use `continue`, `remove()`, or `del`, as long as the final visualization stays accurate.
- Long titles can be split with `\n` inside the string and a smaller `fontsize` to fit.
- Writing `json.dumps(data, indent=4)` to a new file makes a huge one-line dataset human-readable without altering the original.
- Some APIs and files nest deeply; you only ever navigate one or two levels at a time.
- Calling `px.colors.named_colorscales()` in a terminal lists all available Plotly color scales.
- A trailing comma after the last argument in a multi-line call is a common style habit that simplifies adding arguments later.
- You can download your own weather data from NOAA's Climate Data Online search tool by choosing Daily Summaries, a ZIP code and station, then the "Custom GHCN-Daily CSV" output format.

## Key Takeaways
- Open and parse CSV files using `Path`, `splitlines()`, and `csv.reader()`, and locate columns by inspecting the header with `enumerate()`.
- Convert date strings to datetime objects with `strptime()` and plot them properly using `autofmt_xdate()`.
- Layer multiple data series on one Matplotlib chart and use `fill_between()` with `alpha` to highlight ranges.
- Write resilient data-processing code with `try`/`except`/`else` so missing values don't break a visualization.
- Load GeoJSON with `json.loads()` and drill into `features`, `properties`, and `geometry` to extract magnitudes and coordinates.
- Build and customize interactive world maps with `px.scatter_geo()`, using `size`, `color`, `projection`, and `hover_name` to communicate the data clearly.
