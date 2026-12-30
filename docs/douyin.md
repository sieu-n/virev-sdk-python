# Douyin API for Python

[All docs](README.md) · [API reference](https://api.virev.ai/docs) · [README](../README.md)

Douyin: `/v2/douyin/creator` for one creator and `/v2/douyin/post` for one post. `include` picks what comes back, and each part bills on its own.

Install it with `pip install virev` and set `VIREV_API_KEY` to your key from https://api.virev.ai/dashboard/keys.

```python
from virev import Virev

client = Virev()  # reads VIREV_API_KEY
```

## Typed methods

Each method takes the subject first and each part of the answer as a named argument, and answers typed objects.

### Creator: `client.douyin.creator()`

`GET /v2/douyin/creator`. Vet a Douyin creator's reach and videos.

One Douyin account: pick its details and its videos.

A list part takes a count, such as `posts:200`.

This call takes no `Idempotency-Key`. Sending it again is a new call: it reads again, is charged again, and starts another job for a list too long for one call.

```python
answer = client.douyin.creator("https://www.douyin.com/user/MS4wLjABAAAAqToDPmMuXPVGt7jNJTgewNGXmImMr0EgMwiN0VygLOQ", account=True, posts=20)
```

| Input                         | What it takes                                                                                                                                                                                                                                           |
| ----------------------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| `sec_uid`, the first argument | The account's `sec_uid`, the id after /user/ in its profile link, such as `MS4wLjABAAAAqToDPmMuXPVGt7jNJTgewNGXmImMr0EgMwiN0VygLOQ`. A profile link, a handle and a numeric id read any public account too.                                             |
| `url`                         | A link instead of `sec_uid`, read the same way.                                                                                                                                                                                                         |
| `handle`                      | A Douyin id (抖音号): the handle the account picked, in any case, or its numeric short id. A douyin.com/user/ link, a v.douyin.com share link, a sec_uid or a numeric user id also reads here. A number is read as a short id first, then as a user id. |
| `user_id`                     | A Douyin account's numeric user id, the `data.id` of an answer.                                                                                                                                                                                         |

With no part named, the call reads `account` and `posts`. Each part bills on its own, and a part that fails is not billed.

| Part      | Argument       | What it reads                                                                                                                                                                                                                                                                                    | Price                                              | Items a call                                   |
| --------- | -------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------ | -------------------------------------------------- | ---------------------------------------------- |
| `account` | `account=True` | Account details. Name, bio, avatar, followers, following, total likes, video count, verification and location.                                                                                                                                                                                   | $0.0001                                            |                                                |
| `posts`   | `posts=100`    | Videos. The latest videos and photo posts, newest first, with likes, comments, shares and saves. Douyin publishes no view count. The list ends where Douyin stops showing it to a logged-out visitor, about 14 days back for an account that posts many times a day and further back for others. | $0.20 per 1,000 distinct videos, at least 5 a call | 20 by default, up to 504 a call, more as a job |

| Argument                 | What it does                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                 |
| ------------------------ | ---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| `cached`                 | How old a saved read may be. `live` always reads live, `auto` (default) answers a read saved in the last 24 hours and reads live past that, `cache_only` answers saved reads only. Under `auto`, when the account part’s live read cannot finish, it answers the newest record we stored of any age, with that record’s `fetched_at`, the failure in `live_error` and our last store time in `stored_at`. It applies to every part, the AI profile too. A raw part answers the saved copy of what the network sent, under the same rule, and the email part keeps a find for 21 days under `auto`. `<part>@<cached>` in `include` sets one part apart, such as `posts@live`. |
| `files`                  | A comma list of files to save for the included parts: `profile_picture`, `thumbnail`, `image`, `video`. Each item links its saved files under `files`. Each saved file’s link stops working at the Unix time in its `e` parameter, so download the files you keep. Leave this parameter out to use the platform links instead.                                                                                                                                                                                                                                                                                                                                               |
| `cursor`                 | The `next_cursor` of an earlier answer, with `include` naming that one list.                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                 |
| `posts_since`            | Keep `posts` to items on or after this date: `2025-09-01` or an RFC3339 time with a zone. The read ends at the count or this date, whichever it reaches first.                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                               |
| `posts_until`            | Keep `posts` to items on or before this date; `2025-09-30` covers that whole day in UTC. On a list that sends only an age label, such as "3 weeks ago", both dates read the newest date the label allows.                                                                                                                                                                                                                                                                                                                                                                                                                                                                    |
| `callback_url`           | An HTTPS URL that gets a POST when a crawl job this call started ends, with the job and its cost. It applies to each list whose rest runs as a job; a call that starts none ignores it. Send the POST’s Authorization in the `Callback-Authorization` header. This call takes no `Idempotency-Key`, so sending it again is a new call: it is charged again and starts its own jobs.                                                                                                                                                                                                                                                                                          |
| `callback_authorization` | The `Authorization` header of the POST to `callback_url`, such as `Bearer <your secret>`. The client sends it in the `Callback-Authorization` header, never in the URL.                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                      |

`client.douyin.creator_items()` yields each item of one list part, such as `posts=500`, across as many calls as it needs.

### Video: `client.douyin.post()`

`GET /v2/douyin/post`. Check how one video performed and who commented.

One Douyin video or photo post: pick its details, comments and related videos.

A list part takes a count, such as `comments:200`.

This call takes no `Idempotency-Key`. Sending it again is a new call: it reads again, is charged again, and starts another job for a list too long for one call.

```python
answer = client.douyin.post("https://www.douyin.com/video/7716890282016378127", post=True, comments=20)
```

| Input                     | What it takes                                                                                                                                                                                                                                                            |
| ------------------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------ |
| `url`, the first argument | The video or photo post to read: its link, such as `https://www.douyin.com/video/7716890282016378127`, a /note/ link, any douyin.com link with `?modal_id=`, or a `v.douyin.com` share link, alone or in the text the app copies with it. Its numeric id reads here too. |
| `aweme_id`                | A numeric Douyin video id. A post link still reads here, and belongs in url.                                                                                                                                                                                             |

With no part named, the call reads `post` and `comments`. Each part bills on its own, and a part that fails is not billed.

| Part       | Argument       | What it reads                                                                                                               | Price                                                  | Items a call                                   |
| ---------- | -------------- | --------------------------------------------------------------------------------------------------------------------------- | ------------------------------------------------------ | ---------------------------------------------- |
| `post`     | `post=True`    | Video details. Caption, likes, comments, shares, saves, hashtags, sound, length and author. Douyin publishes no view count. | $0.0001                                                |                                                |
| `comments` | `comments=100` | Comments. Its top-level comments in Douyin's order, each with its likes, reply count, author and region.                    | $0.0086 per 1,000 distinct comments, at least 5 a call | 20 by default, up to 627 a call, more as a job |
| `related`  | `related=True` | Related videos. The videos Douyin shows next to this one.                                                                   | $0.00041                                               |                                                |

| Argument                 | What it does                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                 |
| ------------------------ | ---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| `cached`                 | How old a saved read may be. `live` always reads live, `auto` (default) answers a read saved in the last 24 hours and reads live past that, `cache_only` answers saved reads only. Under `auto`, when the account part’s live read cannot finish, it answers the newest record we stored of any age, with that record’s `fetched_at`, the failure in `live_error` and our last store time in `stored_at`. It applies to every part, the AI profile too. A raw part answers the saved copy of what the network sent, under the same rule, and the email part keeps a find for 21 days under `auto`. `<part>@<cached>` in `include` sets one part apart, such as `posts@live`. |
| `files`                  | A comma list of files to save for the included parts: `thumbnail`, `image`, `video`. Each item links its saved files under `files`. Each saved file’s link stops working at the Unix time in its `e` parameter, so download the files you keep. Leave this parameter out to use the platform links instead.                                                                                                                                                                                                                                                                                                                                                                  |
| `cursor`                 | The `next_cursor` of an earlier answer, with `include` naming that one list.                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                 |
| `callback_url`           | An HTTPS URL that gets a POST when a crawl job this call started ends, with the job and its cost. It applies to each list whose rest runs as a job; a call that starts none ignores it. Send the POST’s Authorization in the `Callback-Authorization` header. This call takes no `Idempotency-Key`, so sending it again is a new call: it is charged again and starts its own jobs.                                                                                                                                                                                                                                                                                          |
| `callback_authorization` | The `Authorization` header of the POST to `callback_url`, such as `Bearer <your secret>`. The client sends it in the `Callback-Authorization` header, never in the URL.                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                      |

`client.douyin.post_items()` yields each item of one list part, such as `comments=500`, across as many calls as it needs.

## More endpoints

Douyin profiles, posts, comments and related posts at `/v2/raw/douyin/<op>`, plus stored profiles and posts.

`client.request` calls each of these with the same key, retries and errors, and returns the JSON answer.

| Endpoint                                | What it reads          | Use it to                                           | Price                         |
| --------------------------------------- | ---------------------- | --------------------------------------------------- | ----------------------------- |
| `GET /v2/raw/douyin/user_profile`       | Profile                | Check a creator's reach before you reach out        | $0.10 per 1,000 calls         |
| `GET /v2/raw/douyin/aweme_post`         | Posts                  | See what a creator posted lately                    | $0.2000 per 1,000 posts       |
| `GET /v2/raw/douyin/aweme_detail`       | Video                  | Check how one video performed                       | $0.10 per 1,000 calls         |
| `GET /v2/raw/douyin/comment_list`       | Comments               | See what viewers say and where they live            | $0.0086 per 1,000 comments    |
| `GET /v2/raw/douyin/aweme_related`      | Similar videos         | Find similar videos and the creators behind them    | $0.41 per 1,000 calls         |
| `GET /v2/raw/douyin/comment_replies`    | Comment replies        | Read the replies under one comment                  | $0.0021 per 1,000 replies     |
| `GET /v2/raw/douyin/mix_detail`         | Collection             | Check how a whole series performed                  | $0.10 per 1,000 calls         |
| `GET /v2/raw/douyin/mix_list`           | Collections            | See which series a creator runs                     | $0.0085 per 1,000 collections |
| `GET /v2/raw/douyin/mix_aweme`          | Collection videos      | See views of every video in a series                | $0.0440 per 1,000 videos      |
| `GET /v2/raw/douyin/hot_search`         | Trending topics        | See what is trending on Douyin now                  | $0.10 per 1,000 calls         |
| `GET /v2/raw/douyin/danmaku_list`       | Danmaku                | See which moments of a video get reactions          | $0.00091 per 1,000 danmaku    |
| `GET /v2/raw/douyin/challenge_detail`   | Hashtag                | Check how big a hashtag is                          | $0.14 per 1,000 calls         |
| `GET /v2/raw/douyin/challenge_aweme`    | Hashtag videos         | Find the videos under a hashtag                     | $0.0110 per 1,000 videos      |
| `GET /v2/raw/douyin/music_detail`       | Sound                  | Check how many videos use a sound                   | $0.10 per 1,000 calls         |
| `GET /v2/raw/douyin/music_aweme`        | Sound videos           | Find the top videos that use a sound                | $0.0400 per 1,000 videos      |
| `GET /v2/raw/douyin/live_room`          | Live room              | Check how many people watch a live                  | $0.24 per 1,000 calls         |
| `GET /v2/raw/douyin/search_suggestions` | Search suggestions     | See what people search for around a word            | $0.10 per 1,000 calls         |
| `GET /v2/stored/douyin/profile`         | Douyin stored profile  | Get a creator's saved profile instantly and cheaply | $0.10 per 1,000 calls         |
| `GET /v2/stored/douyin/profile/posts`   | Douyin stored posts    | Review a creator's past posts without waiting       | $0.10 per 1,000 calls         |
| `GET /v2/stored/douyin/post/comments`   | Douyin stored comments | Read saved comments on a video instantly            | $0.10 per 1,000 calls         |

```python
data = client.request("GET", "/v2/raw/douyin/user_profile", {"url": "https://www.douyin.com/user/MS4wLjABAAAAsO7ytzQSxOjL9tqK5sqrA7E8-VjwYj_2TbObDS_ZOb4"})
```
