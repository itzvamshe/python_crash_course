# Chapter 17: Working with APIs

## Overview
This chapter shows how to write self-contained programs that fetch their own data from a website through an API and then visualize it. Because the data is retrieved fresh each time the program runs, the resulting chart always reflects current conditions. You use the Requests library to make API calls, explore JSON responses, and build interactive Plotly charts of the most-starred Python projects on GitHub, then apply the same workflow to the Hacker News API.

## Key Concepts
- **API (application programming interface)** — A part of a website designed for programs rather than people. You request specific information through carefully structured URLs.
- **API call** — A request to an API endpoint. The response typically comes back as JSON or CSV, ready to be parsed.
- **Endpoint and query string** — The base URL (e.g. `https://api.github.com/`) plus a path like `search/repositories`, then a `?` and parameters such as `q=language:python+sort:stars`.
- **Git and GitHub** — Git is a distributed version control system that tracks file changes and lets you commit and revert states. GitHub hosts repositories and lets users "star" projects, making stars a useful popularity signal.
- **Requests library** — Installed with `pip install --user requests` (or plain `pip install` inside a virtual environment). `requests.get(url, headers=headers)` returns a response object.
- **Status code** — `r.status_code` reports whether the request succeeded; 200 means success.
- **Response headers** — GitHub recommends a version header (`Accept: application/vnd.github.v3+json`) that asks for a specific API version and JSON output.
- **`r.json()`** — Converts the JSON response body into a Python dictionary.
- **Response structure** — GitHub's search result has `total_count`, `incomplete_results`, and `items`. Each item in `items` is a dictionary describing one repository (78 keys in the book's example).
- **Rate limits** — A cap on requests in a time window. Visit `/rate_limit` to see `limit`, `remaining`, and `reset` (Unix/epoch time). GitHub's search API allows 10 requests per minute; a token raises the limit.
- **Plotly Express `px.bar()`** — Builds a bar chart from x and y lists; height encodes a value such as star count.
- **`fig.update_layout()`** — Adjusts chart-level styling like title and axis font sizes, using underscore-connected names such as `title_font_size`.
- **`fig.update_traces()`** — Adjusts the plotted data itself, e.g. `marker_color` and `marker_opacity`.
- **Tooltips / `hover_name`** — Hover text shown per bar; can include HTML like `<br />` for line breaks.
- **Clickable labels** — Because Plotly accepts HTML in text, x-axis labels can be anchor tags linking to each project.
- **Hacker News API** — Unauthenticated JSON endpoints: `item/<id>.json` for one article, `topstories.json` for a list of top IDs.
- **`itemgetter()`** — From `operator`, used as a sort key to order a list of dictionaries by one field.

## Code Patterns

Making a call and inspecting the response:
```python
import requests

url = "https://api.github.com/search/repositories"
url += "?q=language:python+sort:stars+stars:>10000"
headers = {"Accept": "application/vnd.github.v3+json"}
r = requests.get(url, headers=headers)
print(f"Status code: {r.status_code}")
response_dict = r.json()
print(response_dict.keys())
```

Collecting names and stars:
```python
repo_dicts = response_dict['items']
repo_names, stars = [], []
for repo_dict in repo_dicts:
    repo_names.append(repo_dict['name'])
    stars.append(repo_dict['stargazers_count'])
```

Building and styling the bar chart:
```python
import plotly.express as px
title = "Most-Starred Python Projects on GitHub"
labels = {'x': 'Repository', 'y': 'Stars'}
fig = px.bar(x=repo_names, y=stars, title=title, labels=labels)
fig.update_layout(title_font_size=28, xaxis_title_font_size=20,
        yaxis_title_font_size=20)
fig.update_traces(marker_color='SteelBlue', marker_opacity=0.6)
fig.show()
```

Custom tooltips and clickable links:
```python
owner = repo_dict['owner']['login']
description = repo_dict['description']
hover_text = f"{owner}<br />{description}"
repo_url = repo_dict['html_url']
repo_link = f"<a href='{repo_url}'>{repo_name}</a>"
```

Querying Hacker News and sorting by comments:
```python
from operator import itemgetter

submission_ids = r.json()
submission_dicts = []
for submission_id in submission_ids[:5]:
    url = f"https://hacker-news.firebaseio.com/v0/item/{submission_id}.json"
    r = requests.get(url)
    response_dict = r.json()
    submission_dict = {
        'title': response_dict['title'],
        'hn_link': f"https://news.ycombinator.com/item?id={submission_id}",
        'comments': response_dict['descendants'],
    }
    submission_dicts.append(submission_dict)
submission_dicts = sorted(submission_dicts, key=itemgetter('comments'),
                          reverse=True)
```

## Important Details / Gotchas
- The `incomplete_results` flag being `True` means GitHub timed out before finishing the search; adding `stars:>10000` narrows the query enough to get a complete result.
- Always print `status_code` while exploring an API so a failed request is obvious.
- There is no fixed list of available fields — read the API documentation or dump a sample dictionary's keys to discover them.
- The GitHub response nests data: `repo_dict['owner']` is itself a dictionary, so the owner name needs `['owner']['login']`.
- Rate limits matter. The `reset` value is epoch time, and hitting the quota returns a short error response; wait for the reset or use a token.
- Plotly's underscore naming convention (`title_font_size`, `xaxis_title_font_size`) is consistent across the docs; `update_layout()` handles chart-level pieces while `update_traces()` handles data markers.
- Any named CSS color works for `marker_color`; opacity ranges from 0 (invisible) to 1.0 (fully opaque).
- `hover_name` is passed a list of strings, one per bar — the same mechanism used for earthquake map labels in Chapter 16.
- The Hacker News `descendants` count (total comments) is usually larger than the number of direct `kids` because replies nest.
- Promotional Hacker News posts have comments disabled, so `response_dict['descendants']` raises `KeyError`; wrap the dictionary construction in `try`/`except` to skip them.
- Sorting with `itemgetter('comments')` plus `reverse=True` puts the most-discussed stories first.

## Key Takeaways
- Install and use Requests to make API calls and read JSON responses into Python dictionaries.
- Verify success with `status_code` and check `incomplete_results` or equivalent flags before trusting a dataset.
- Explore an unfamiliar response by printing its keys and selected values before building a visualization.
- Build interactive Plotly bar charts and refine them with `update_layout()`, `update_traces()`, custom hover text, and clickable HTML labels.
- Understand and monitor API rate limits so your programs stay within allowed usage.
- Apply the same call → parse → collect → sort → visualize workflow to any API, as demonstrated with GitHub and Hacker News.
