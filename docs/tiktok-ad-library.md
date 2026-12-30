# TikTok Ad Library API for Python

[All docs](README.md) · [API reference](https://api.virev.ai/docs) · [README](../README.md)

Find an advertiser, see how many ads it runs per day and country, and read TikTok's top ads. At `/v2/raw/tiktok/<op>`.

Install it with `pip install virev` and set `VIREV_API_KEY` to your key from https://api.virev.ai/dashboard/keys.

```python
from virev import Virev

client = Virev()  # reads VIREV_API_KEY
```

## Endpoints

`client.request` calls each of these with the same key, retries and errors, and returns the JSON answer.

| Endpoint                                    | What it reads          | Use it to                             | Price                 |
| ------------------------------------------- | ---------------------- | ------------------------------------- | --------------------- |
| `GET /v2/raw/tiktok/top_ads`                | Top ads                | See the best ads in a country         | $0.11 per 1,000 calls |
| `GET /v2/raw/tiktok/top_ad`                 | Top ad                 | Look up one top ad's text and results | $0.10 per 1,000 calls |
| `GET /v2/raw/tiktok/top_ad_timeline`        | Top ad by second       | See which second of an ad wins clicks | $0.10 per 1,000 calls |
| `GET /v2/raw/tiktok/ad_library_advertisers` | Ad Library advertisers | Find a brand in the TikTok Ad Library | $0.10 per 1,000 calls |
| `GET /v2/raw/tiktok/ad_library_report`      | Ad Library report      | Count a brand's new ads each day      | $0.10 per 1,000 calls |
| `GET /v2/raw/tiktok/ad_library_stats`       | Ad Library totals      | Count the ads published in a country  | $0.10 per 1,000 calls |

```python
data = client.request("GET", "/v2/raw/tiktok/top_ads", {"country": "all"})
```
