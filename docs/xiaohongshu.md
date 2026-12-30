# Xiaohongshu API for Python

[All docs](README.md) · [API reference](https://api.virev.ai/docs) · [README](../README.md)

Xiaohongshu: `/v2/xiaohongshu/creator` for one creator and `/v2/xiaohongshu/note` for one note. `include` picks what comes back, and each part bills on its own.

Install it with `pip install virev` and set `VIREV_API_KEY` to your key from https://api.virev.ai/dashboard/keys.

```python
from virev import Virev

client = Virev()  # reads VIREV_API_KEY
```

## Typed methods

Each method takes the subject first and each part of the answer as a named argument, and answers typed objects.

### Creator: `client.xiaohongshu.creator()`

`GET /v2/xiaohongshu/creator`. Vet a Xiaohongshu creator's reach and notes.

One Xiaohongshu creator's profile.

```python
answer = client.xiaohongshu.creator("https://www.xiaohongshu.com/user/profile/5ffe8039000000000101f5cf", account=True)
```

| Input                         | What it takes                                                                                                                              |
| ----------------------------- | ------------------------------------------------------------------------------------------------------------------------------------------ |
| `user_id`, the first argument | The creator's 24-hex user id or `https://www.xiaohongshu.com/user/profile/<id>` link, on rednote.com too.                                  |
| `url`                         | A link instead of `user_id`, read the same way.                                                                                            |
| `handle`                      | The red id a creator page shows (小红书号), with or without @, which finds only creators we have saved; any other answers 404 `not_found`. |

With no part named, the call reads `account`. Each part bills on its own, and a part that fails is not billed.

| Part      | Argument       | What it reads                                                                                                                                | Price    | Items a call |
| --------- | -------------- | -------------------------------------------------------------------------------------------------------------------------------------------- | -------- | ------------ |
| `account` | `account=True` | Profile. Name, bio, avatar, follower and following counts, likes and saves, IP location, profession tags and the covers of the latest notes. | $0.00072 |              |

| Argument | What it does                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                 |
| -------- | ---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| `cached` | How old a saved read may be. `live` always reads live, `auto` (default) answers a read saved in the last 24 hours and reads live past that, `cache_only` answers saved reads only. Under `auto`, when the account part’s live read cannot finish, it answers the newest record we stored of any age, with that record’s `fetched_at`, the failure in `live_error` and our last store time in `stored_at`. It applies to every part, the AI profile too. A raw part answers the saved copy of what the network sent, under the same rule, and the email part keeps a find for 21 days under `auto`. `<part>@<cached>` in `include` sets one part apart, such as `posts@live`. |

### Note: `client.xiaohongshu.note()`

`GET /v2/xiaohongshu/note`. Check how one note performed and who engaged.

One Xiaohongshu note: its text, counts, media, author and first page of comments.

A list part takes a count, such as `comments:200`.

This call takes no `Idempotency-Key`. Sending it again is a new call: it reads again, is charged again, and starts another job for a list too long for one call.

```python
answer = client.xiaohongshu.note("https://www.xiaohongshu.com/explore/68ca865800000000130040c1", note=True, comments=20)
```

| Input                         | What it takes                                                                                                                                                                                                                  |
| ----------------------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------ |
| `note_id`, the first argument | A note's 24-character id or link, on rednote.com too. Many notes do not open by their id, or by a page link with no `xsec_token`, and answer 424 `target_refused`, so send the shared link in `url`.                           |
| `url`                         | The note's shared link: the one Xiaohongshu's app copies, alone or in the text it copies with it, or a page link that still has its `xsec_token`. Many notes open only this way. The `url` of a Search notes result works too. |

With no part named, the call reads `note` and `comments`. Each part bills on its own, and a part that fails is not billed.

| Part       | Argument       | What it reads                                                                                                                                                                                   | Price                                                  | Items a call                                   |
| ---------- | -------------- | ----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | ------------------------------------------------------ | ---------------------------------------------- |
| `note`     | `note=True`    | Note details. Title, text, English translation, posted and updated time, like, comment, save and share counts, topics, mentions, images or video and author.                                    | $0.0001                                                |                                                |
| `comments` | `comments=100` | Comments. The note's first page of comments, about 10, each with its text, English translation, likes, time, pictures, author and first replies. A logged-out reader gets this first page only. | $0.0084 per 1,000 distinct comments, at least 5 a call | 20 by default, up to 952 a call, more as a job |

| Argument                 | What it does                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                 |
| ------------------------ | ---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| `cached`                 | How old a saved read may be. `live` always reads live, `auto` (default) answers a read saved in the last 24 hours and reads live past that, `cache_only` answers saved reads only. Under `auto`, when the account part’s live read cannot finish, it answers the newest record we stored of any age, with that record’s `fetched_at`, the failure in `live_error` and our last store time in `stored_at`. It applies to every part, the AI profile too. A raw part answers the saved copy of what the network sent, under the same rule, and the email part keeps a find for 21 days under `auto`. `<part>@<cached>` in `include` sets one part apart, such as `posts@live`. |
| `cursor`                 | The `next_cursor` of an earlier answer, with `include` naming that one list.                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                 |
| `callback_url`           | An HTTPS URL that gets a POST when a crawl job this call started ends, with the job and its cost. It applies to each list whose rest runs as a job; a call that starts none ignores it. Send the POST’s Authorization in the `Callback-Authorization` header. This call takes no `Idempotency-Key`, so sending it again is a new call: it is charged again and starts its own jobs.                                                                                                                                                                                                                                                                                          |
| `callback_authorization` | The `Authorization` header of the POST to `callback_url`, such as `Bearer <your secret>`. The client sends it in the `Callback-Authorization` header, never in the URL.                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                      |

`client.xiaohongshu.note_items()` yields each item of one list part, such as `comments=500`, across as many calls as it needs.

## More endpoints

Xiaohongshu (RedNote) explore feed, creators and notes at `/v2/raw/xiaohongshu/<op>`, plus stored notes and creators.

`client.request` calls each of these with the same key, retries and errors, and returns the JSON answer.

| Endpoint                                          | What it reads          | Use it to                                       | Price                      |
| ------------------------------------------------- | ---------------------- | ----------------------------------------------- | -------------------------- |
| `GET /v2/raw/xiaohongshu/explore`                 | Explore feed           | See what is trending on Xiaohongshu now         | $0.0220 per 1,000 results  |
| `GET /v2/raw/xiaohongshu/user_profile`            | Creator                | Check a Xiaohongshu creator's followers and bio | $0.72 per 1,000 calls      |
| `GET /v2/raw/xiaohongshu/note_detail`             | Note                   | Check how one note performed                    | $0.10 per 1,000 calls      |
| `GET /v2/raw/xiaohongshu/comment_replies`         | Comment replies        | Read the replies under one comment              | $0.0056 per 1,000 replies  |
| `GET /v2/raw/xiaohongshu/search_suggestions`      | Search suggestions     | See what people search around a keyword         | $0.10 per 1,000 calls      |
| `GET /v2/raw/xiaohongshu/hot_searches`            | Hot searches           | See top searches in a country Xiaohongshu picks | $0.0270 per 1,000 searches |
| `GET /v2/raw/xiaohongshu/note_comments`           | Note comments          | Read what people say under a note               | $0.0084 per 1,000 comments |
| `GET /v2/raw/xiaohongshu/note_transcript`         | Note transcript        | Read what a video says without watching it      | $0.10 per 1,000 calls      |
| `GET /v2/raw/xiaohongshu/board_notes`             | Board notes            | Browse the notes saved in one album             | $0.0028 per 1,000 notes    |
| `GET /v2/raw/xiaohongshu/search_notes`            | Search notes           | Find notes about a topic or product             | $0.0130 per 1,000 notes    |
| `GET /v2/raw/xiaohongshu/product_detail`          | Product                | Check a product's price, sales and stock        | $0.24 per 1,000 calls      |
| `GET /v2/raw/xiaohongshu/product_recommendations` | More from this shop    | See more products from the same shop            | $0.0079 per 1,000 products |
| `GET /v2/raw/xiaohongshu/live_room`               | Live room              | Check if a room is live, with viewers           | $0.10 per 1,000 calls      |
| `GET /v2/raw/xiaohongshu/live_rooms`              | Live rooms             | See who is live now, by category                | $0.0440 per 1,000 results  |
| `GET /v2/raw/xiaohongshu/share_link`              | Share link             | Find out what a share link opens                | $0.10 per 1,000 calls      |
| `GET /v2/stored/xiaohongshu/note`                 | Stored note            | Look up a saved note's stats instantly          | $0.10 per 1,000 calls      |
| `GET /v2/stored/xiaohongshu/profile`              | Stored creator         | Look up a saved creator instantly               | $0.10 per 1,000 calls      |
| `GET /v2/stored/xiaohongshu/profile/notes`        | Stored creator's notes | Browse a creator's saved notes                  | $0.10 per 1,000 calls      |

```python
data = client.request("GET", "/v2/raw/xiaohongshu/explore", {"channel": "homefeed_recommend", "max_pages": "1"})
```
