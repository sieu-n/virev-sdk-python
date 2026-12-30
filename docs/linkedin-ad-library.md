# LinkedIn Ad Library API for Python

[All docs](README.md) · [API reference](https://api.virev.ai/docs) · [README](../README.md)

Search ads by word, list a company's ads, and open one ad. At `/v2/raw/linkedin/<op>`.

Install it with `pip install virev` and set `VIREV_API_KEY` to your key from https://api.virev.ai/dashboard/keys.

```python
from virev import Virev

client = Virev()  # reads VIREV_API_KEY
```

## Endpoints

`client.request` calls each of these with the same key, retries and errors, and returns the JSON answer.

| Endpoint                              | What it reads      | Use it to                                  | Price                     |
| ------------------------------------- | ------------------ | ------------------------------------------ | ------------------------- |
| `GET /v2/raw/linkedin/ad`             | Ad                 | Study one LinkedIn ad's copy and targeting | $0.10 per 1,000 calls     |
| `GET /v2/raw/linkedin/ads_search`     | Ad search          | Find LinkedIn ads that use a keyword       | $0.0150 per 1,000 results |
| `GET /v2/raw/linkedin/company_ads`    | Company ads        | Pull a competitor's LinkedIn ad history    | $0.0130 per 1,000 results |
| `GET /v2/stored/linkedin/company/ads` | Stored company ads | Review a company's saved LinkedIn ads      | $0.10 per 1,000 calls     |
| `GET /v2/stored/linkedin/ad`          | Stored ad          | Look up a saved LinkedIn ad                | $0.10 per 1,000 calls     |

```python
data = client.request("GET", "/v2/raw/linkedin/ad", {"ad": "https://www.linkedin.com/ad-library/detail/1654993174"})
```
