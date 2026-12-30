# Google Ads API for Python

[All docs](README.md) · [API reference](https://api.virev.ai/docs) · [README](../README.md)

Google's Ads Transparency Center at `/v2/raw/google_ads/<op>`: advertisers, their ads, election ads and removed ads.

Install it with `pip install virev` and set `VIREV_API_KEY` to your key from https://api.virev.ai/dashboard/keys.

```python
from virev import Virev

client = Virev()  # reads VIREV_API_KEY
```

## Endpoints

`client.request` calls each of these with the same key, retries and errors, and returns the JSON answer.

| Endpoint                                    | What it reads      | Use it to                                  | Price                  |
| ------------------------------------------- | ------------------ | ------------------------------------------ | ---------------------- |
| `GET /v2/raw/google_ads/advertiser_ads`     | Advertiser ads     | See the Google ads a competitor runs       | $0.0011 per 1,000 ads  |
| `GET /v2/raw/google_ads/ad`                 | Ad                 | Read a Google ad's words and landing page  | $0.53 per 1,000 calls  |
| `GET /v2/raw/google_ads/advertiser`         | Advertiser         | Check who is behind a Google advertiser    | $0.10 per 1,000 calls  |
| `GET /v2/raw/google_ads/search_advertisers` | Advertiser search  | Find a brand's Google advertiser ID        | $0.10 per 1,000 calls  |
| `GET /v2/raw/google_ads/political_ads`      | Election ads       | Find what a candidate advertises on Google | $0.0011 per 1,000 ads  |
| `GET /v2/raw/google_ads/political_stats`    | Election ad totals | Compare election ad spend in a country     | $0.27 per 1,000 calls  |
| `GET /v2/raw/google_ads/removed_ads`        | Removed ads        | See which ads Google took down             | $0.00024 per 1,000 ads |
| `GET /v2/raw/google_ads/removed_ad`         | Removed ad         | See why Google took down one ad            | $0.10 per 1,000 calls  |

```python
data = client.request("GET", "/v2/raw/google_ads/advertiser_ads", {"advertiser_id": "AR16735076323512287233", "max_pages": "1"})
```
