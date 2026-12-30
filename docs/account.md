# Account API for Python

[All docs](README.md) · [API reference](https://api.virev.ai/docs) · [README](../README.md)

Read your organization's balance, usage and billing. Every call is free.

Install it with `pip install virev` and set `VIREV_API_KEY` to your key from https://api.virev.ai/dashboard/keys.

```python
from virev import Virev

client = Virev()  # reads VIREV_API_KEY
```

## Endpoints

`client.request` calls each of these with the same key, retries and errors, and returns the JSON answer.

| Endpoint                  | What it reads                  | Use it to                                  | Price |
| ------------------------- | ------------------------------ | ------------------------------------------ | ----- |
| `GET /v2/balance`         | Get your balance               | Top up before your credit runs out         | Free  |
| `GET /v2/usage`           | Get your usage                 | See what you spend each day                | Free  |
| `GET /v2/usage/calls`     | List your calls                | Look up any call and its cost              | Free  |
| `GET /v2/usage/files`     | Get your file storage          | See what your saved files cost             | Free  |
| `GET /v2/billing`         | Get your billing               | Check credit, auto top-up and plan at once | Free  |
| `GET /v2/billing/history` | List your payments and credits | Match payments with your own books         | Free  |

```python
data = client.request("GET", "/v2/usage", {"group_by": "day"})
```
