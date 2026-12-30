# X (Twitter) API for Python

[All docs](README.md) · [API reference](https://api.virev.ai/docs) · [README](../README.md)

X (Twitter): `/v2/x/creator` for one creator and `/v2/x/post` for one post. `include` picks what comes back, and each part bills on its own.

Install it with `pip install virev` and set `VIREV_API_KEY` to your key from https://api.virev.ai/dashboard/keys.

```python
from virev import Virev

client = Virev()  # reads VIREV_API_KEY
```

## Typed methods

Each method takes the subject first and each part of the answer as a named argument, and answers typed objects.

### Person: `client.x.creator()`

`GET /v2/x/creator`. Vet a person's reach and tweets on X.

One X account: pick its profile, tweets, most liked tweets, highlights and similar accounts.

A list part takes a count, such as `posts:200`.

This call takes no `Idempotency-Key`. Sending it again is a new call: it reads again, is charged again, and starts another job for a list too long for one call.

```python
answer = client.x.creator("NASA", account=True, posts=20)
```

| Input                        | What it takes                                                                                                                                |
| ---------------------------- | -------------------------------------------------------------------------------------------------------------------------------------------- |
| `handle`, the first argument | The account's handle, the name in its profile link. Type `NASA`, `@NASA` or paste `https://x.com/NASA`. An older twitter.com link works too. |
| `url`                        | A link instead of `handle`, read the same way.                                                                                               |
| `user_id`                    | An account's numeric id.                                                                                                                     |

With no part named, the call reads `account` and `posts`. Each part bills on its own, and a part that fails is not billed.

| Part         | Argument         | What it reads                                                                                                                                                                                                                                                                          | Price                                                  | Items a call                                     |
| ------------ | ---------------- | -------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | ------------------------------------------------------ | ------------------------------------------------ |
| `account`    | `account=True`   | Profile. Name, bio, location, website, join date, check, followers, following, tweet and media counts and the tweets it liked.                                                                                                                                                         | $0.0001                                                |                                                  |
| `posts`      | `posts=100`      | Tweets. Its tweets and reposts, newest first after the pinned one, with their counts. `posts_since_id` keeps only those newer than a tweet you hold. For most people X gives the pinned one and the 4 latest. A business or government account, with a gold or grey check, gives more. | $0.008 per 1,000 distinct tweets, at least 5 a call    | 20 by default, up to 1,280 a call, more as a job |
| `top_posts`  | `top_posts=100`  | Most liked tweets. The account's about 100 tweets with the most likes, most liked first, with their counts. X gives none for many business and government accounts, and an empty list is not billed.                                                                                   | $0.0077 per 1,000 distinct tweets, at least 20 a call  | 20 by default, up to 1,200 a call, more as a job |
| `highlights` | `highlights=100` | Highlights. The tweets the person picked for their profile's Highlights tab.                                                                                                                                                                                                           | $0.0085 per 1,000 distinct tweets, at least 5 a call   | 20 by default, up to 1,160 a call, more as a job |
| `similar`    | `similar=100`    | Similar accounts. The accounts X suggests next to this one.                                                                                                                                                                                                                            | $0.0027 per 1,000 distinct accounts, at least 5 a call | 20 by default, up to 3,399 a call, more as a job |

| Argument                 | What it does                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                 |
| ------------------------ | ---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| `cached`                 | How old a saved read may be. `live` always reads live, `auto` (default) answers a read saved in the last 24 hours and reads live past that, `cache_only` answers saved reads only. Under `auto`, when the account part’s live read cannot finish, it answers the newest record we stored of any age, with that record’s `fetched_at`, the failure in `live_error` and our last store time in `stored_at`. It applies to every part, the AI profile too. A raw part answers the saved copy of what the network sent, under the same rule, and the email part keeps a find for 21 days under `auto`. `<part>@<cached>` in `include` sets one part apart, such as `posts@live`. |
| `cursor`                 | The `next_cursor` of an earlier answer, with `include` naming that one list.                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                 |
| `posts_since`            | Keep `posts` to items on or after this date: `2025-09-01` or an RFC3339 time with a zone. The read ends at the count or this date, whichever it reaches first.                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                               |
| `posts_until`            | Keep `posts` to items on or before this date; `2025-09-30` covers that whole day in UTC. On a list that sends only an age label, such as "3 weeks ago", both dates read the newest date the label allows.                                                                                                                                                                                                                                                                                                                                                                                                                                                                    |
| `posts_media`            | For `posts`. Keep only posts that hold a photo or a video. `any` takes both and `video` takes GIFs too. A repost counts by the post it shares. After about 8 seconds a live call answers the posts it found, fewer than asked or none, with a cursor to read on.                                                                                                                                                                                                                                                                                                                                                                                                             |
| `posts_exclude_reposts`  | For `posts`. `true` leaves out the posts of others that the account reposted. Default `false`. After about 8 seconds a live call answers the posts it found, fewer than asked or none, with a cursor to read on.                                                                                                                                                                                                                                                                                                                                                                                                                                                             |
| `posts_exclude_pinned`   | For `posts`. `true` leaves out the post pinned to the top of the profile. Default `false`.                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                   |
| `posts_since_id`         | For `posts`. The id of a post you already hold. The list answers and bills only the posts written after it, and ends there, also when that post was deleted. `stopped` says `since` when the list got back to it, and `limit` when X showed no older post before that. Send it again with `cursor`.                                                                                                                                                                                                                                                                                                                                                                          |
| `callback_url`           | An HTTPS URL that gets a POST when a crawl job this call started ends, with the job and its cost. It applies to each list whose rest runs as a job; a call that starts none ignores it. Send the POST’s Authorization in the `Callback-Authorization` header. This call takes no `Idempotency-Key`, so sending it again is a new call: it is charged again and starts its own jobs.                                                                                                                                                                                                                                                                                          |
| `callback_authorization` | The `Authorization` header of the POST to `callback_url`, such as `Bearer <your secret>`. The client sends it in the `Callback-Authorization` header, never in the URL.                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                      |

`client.x.creator_items()` yields each item of one list part, such as `posts=500`, across as many calls as it needs.

### Tweet: `client.x.post()`

`GET /v2/x/post`. Check how one tweet did and who replied.

One tweet: pick its details, replies, thread, author, video transcript and earlier versions. X shows only the few replies it ranks first.

A list part takes a count, such as `comments:200`.

This call takes no `Idempotency-Key`. Sending it again is a new call: it reads again, is charged again, and starts another job for a list too long for one call.

```python
answer = client.x.post("https://x.com/NASA/status/2135487987471258051", post=True, comments=20)
```

| Input                          | What it takes                                                                                                                            |
| ------------------------------ | ---------------------------------------------------------------------------------------------------------------------------------------- |
| `tweet_id`, the first argument | The tweet to read: its link, such as `https://x.com/NASA/status/2135391832578126157`, on twitter.com too, or only the number at its end. |
| `url`                          | A link instead of `tweet_id`, read the same way.                                                                                         |

With no part named, the call reads `post` and `comments`. Each part bills on its own, and a part that fails is not billed.

| Part         | Argument          | What it reads                                                                                                                                                                                                | Price                             | Items a call                                  |
| ------------ | ----------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------ | --------------------------------- | --------------------------------------------- |
| `post`       | `post=True`       | Tweet details. Its whole text, photos and videos, poll, link card, author, the tweet it quotes, and its replies, reposts, quotes, likes, bookmarks and views.                                                | $0.0001                           |                                               |
| `comments`   | `comments=100`    | Replies. The replies X ranks first, each with its text, media, counts, author and the answers under it. X shows a signed-out reader about 3 replies per tweet, and `replies` on the tweet is its full count. | $0.018 per 1,000 distinct replies | 3 by default, up to 303 a call, more as a job |
| `thread`     | `thread=True`     | Thread. The tweets it replies to, the tweet itself, and its author's own next tweets, in reading order. A tweet in no thread answers alone and is not billed.                                                | $0.0001                           |                                               |
| `author`     | `author=True`     | Author. The account that wrote it: name, bio, location, website, join date, check, followers, following and tweet counts.                                                                                    | $0.0001                           |                                               |
| `transcript` | `transcript=True` | Transcript. The words said in its video, whole and caption by caption with their times, in the language `transcript_language` names.                                                                         | $0.0001                           |                                               |
| `edits`      | `edits=True`      | Edit history. Every version of an edited tweet, the newest first, each with its text and counts. A tweet that was never edited answers an empty list and is not billed.                                      | $0.0001                           |                                               |

| Argument                 | What it does                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                 |
| ------------------------ | ---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| `cached`                 | How old a saved read may be. `live` always reads live, `auto` (default) answers a read saved in the last 24 hours and reads live past that, `cache_only` answers saved reads only. Under `auto`, when the account part’s live read cannot finish, it answers the newest record we stored of any age, with that record’s `fetched_at`, the failure in `live_error` and our last store time in `stored_at`. It applies to every part, the AI profile too. A raw part answers the saved copy of what the network sent, under the same rule, and the email part keeps a find for 21 days under `auto`. `<part>@<cached>` in `include` sets one part apart, such as `posts@live`. |
| `cursor`                 | The `next_cursor` of an earlier answer, with `include` naming that one list.                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                 |
| `transcript_language`    | For `transcript`. The caption track's language code; X's first track when left out.                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                          |
| `callback_url`           | An HTTPS URL that gets a POST when a crawl job this call started ends, with the job and its cost. It applies to each list whose rest runs as a job; a call that starts none ignores it. Send the POST’s Authorization in the `Callback-Authorization` header. This call takes no `Idempotency-Key`, so sending it again is a new call: it is charged again and starts its own jobs.                                                                                                                                                                                                                                                                                          |
| `callback_authorization` | The `Authorization` header of the POST to `callback_url`, such as `Bearer <your secret>`. The client sends it in the `Callback-Authorization` header, never in the URL.                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                      |

`client.x.post_items()` yields each item of one list part, such as `comments=500`, across as many calls as it needs.

## More endpoints

Tweets with their replies, threads and authors, and accounts with their tweets, at `/v2/raw/x/<op>`.

`client.request` calls each of these with the same key, retries and errors, and returns the JSON answer.

| Endpoint                               | What it reads               | Use it to                                | Price                      |
| -------------------------------------- | --------------------------- | ---------------------------------------- | -------------------------- |
| `GET /v2/raw/x/tweet`                  | Tweet details               | Track a tweet's views, likes and reposts | $0.10 per 1,000 calls      |
| `GET /v2/raw/x/tweet_replies`          | Tweet replies               | Read what people reply to a tweet        | $0.0180 per 1,000 replies  |
| `GET /v2/raw/x/tweet_thread`           | Tweet thread                | Read a whole thread in order             | $0.10 per 1,000 calls      |
| `GET /v2/raw/x/tweet_author`           | Tweet author                | See who wrote a tweet and their reach    | $0.10 per 1,000 calls      |
| `GET /v2/raw/x/user`                   | Profile                     | Check a person's X followers and bio     | $0.10 per 1,000 calls      |
| `GET /v2/raw/x/user_tweets`            | User tweets                 | See an account's newest tweets           | $0.0080 per 1,000 tweets   |
| `GET /v2/raw/x/user_top_tweets`        | Most liked tweets           | Find an account's most liked tweets      | $0.0077 per 1,000 tweets   |
| `GET /v2/raw/x/user_highlights`        | User highlights             | See the tweets an account shows off      | $0.0085 per 1,000 tweets   |
| `GET /v2/raw/x/similar_users`          | Similar accounts            | Find more accounts like one you know     | $0.0027 per 1,000 accounts |
| `GET /v2/raw/x/search_users`           | Search people               | Find accounts by words in their bio      | $0.0048 per 1,000 accounts |
| `GET /v2/raw/x/topic_tweets`           | Popular tweets on a topic   | See what is popular on a topic           | $0.0064 per 1,000 tweets   |
| `GET /v2/raw/x/trending_tweets`        | Popular tweets              | See the top tweets of the week           | $0.0072 per 1,000 tweets   |
| `GET /v2/raw/x/trends`                 | Trends                      | See what trends in a country now         | $0.10 per 1,000 calls      |
| `GET /v2/raw/x/trend_locations`        | Trend locations             | Find the number of a trend place         | $0.10 per 1,000 calls      |
| `GET /v2/raw/x/list`                   | List details                | Check who runs a list and its size       | $0.10 per 1,000 calls      |
| `GET /v2/raw/x/community`              | Community details           | Check a community before you post there  | $0.10 per 1,000 calls      |
| `GET /v2/raw/x/community_tweets`       | Community tweets            | See what does well in a community        | $0.0071 per 1,000 tweets   |
| `GET /v2/raw/x/follows`                | Follow check                | Check that a contest entrant follows you | $0.10 per 1,000 calls      |
| `GET /v2/raw/x/community_media_tweets` | Community photos and videos | See which visuals work in a community    | $0.0041 per 1,000 tweets   |
| `GET /v2/raw/x/tweet_translation`      | Tweet translation           | Read a tweet in your own language        | $0.10 per 1,000 calls      |
| `GET /v2/raw/x/tweet_transcript`       | Tweet transcript            | Turn a tweet video into text             | $0.10 per 1,000 calls      |
| `GET /v2/raw/x/tweet_edits`            | Tweet edit history          | See what a tweet said before its edit    | $0.10 per 1,000 calls      |
| `GET /v2/raw/x/tweet_embed`            | Tweet embed code            | Show a tweet on your own page            | $0.10 per 1,000 calls      |
| `GET /v2/raw/x/list_followers`         | List followers              | See who follows a list on your subject   | $0.0058 per 1,000 accounts |
| `GET /v2/raw/x/user_lists`             | Lists an account made       | See how an account sorts other people    | $0.0170 per 1,000 lists    |
| `GET /v2/raw/x/user_listed_in`         | Lists an account is on      | See what people know an account for      | $0.0032 per 1,000 lists    |
| `GET /v2/raw/x/user_followed_lists`    | Lists an account follows    | See which lists an account reads         | $0.0480 per 1,000 lists    |
| `GET /v2/raw/x/search_lists`           | Search lists                | Find lists of people in your field       | $0.0037 per 1,000 lists    |
| `GET /v2/raw/crawl/x/tweet`            | X (Twitter) embedded tweet  | Check one tweet's text, author and likes | $0.10 per 1,000 calls      |

```python
data = client.request("GET", "/v2/raw/x/tweet", {"tweet_id": "https://x.com/NASA/status/2130037478379663637"})
```
