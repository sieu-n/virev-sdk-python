# Google Play API for Python

[All docs](README.md) · [API reference](https://api.virev.ai/docs) · [README](../README.md)

An app's reviews, the store's charts and search, and a developer's apps, at `/v2/raw/google_play/<op>`.

Install it with `pip install virev` and set `VIREV_API_KEY` to your key from https://api.virev.ai/dashboard/keys.

```python
from virev import Virev

client = Virev()  # reads VIREV_API_KEY
```

## Endpoints

`client.request` calls each of these with the same key, retries and errors, and returns the JSON answer.

| Endpoint                                     | What it reads      | Use it to                                   | Price                     |
| -------------------------------------------- | ------------------ | ------------------------------------------- | ------------------------- |
| `GET /v2/raw/google_play/app_reviews`        | App reviews        | Read what people like and hate about apps   | $0.0022 per 1,000 reviews |
| `GET /v2/raw/google_play/store_chart`        | Store charts       | See which apps lead a store and category    | $0.0140 per 1,000 apps    |
| `GET /v2/raw/google_play/search_apps`        | Search apps        | Find the apps that rank for your words      | $0.0150 per 1,000 apps    |
| `GET /v2/raw/google_play/search_suggestions` | Search suggestions | See what people search the app store for    | $0.10 per 1,000 calls     |
| `GET /v2/raw/google_play/developer_apps`     | Developer's apps   | See every app a rival publishes             | $0.0120 per 1,000 apps    |
| `GET /v2/raw/crawl/google/play-app`          | Google Play app    | Check an app's rating, installs and reviews | $1.30 per 1,000 calls     |

```python
data = client.request("GET", "/v2/raw/google_play/app_reviews", {"package_name": "com.spotify.music", "max_pages": "1"})
```
