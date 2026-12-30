# virev

The Python client for the [api.virev.ai](https://api.virev.ai) Social Data API. It has one namespace per network and one method per subject, such as `client.instagram.creator` and `client.instagram.post`, plus the job routes. The other endpoints, such as the `/v2/raw` reads of every network, have no typed method, and `client.request` calls them.

## Install

```sh
pip install virev
```

It needs Python 3.9 or newer and depends on `httpx` only. `to_pandas()` also needs `pip install pandas`.

<!-- sdk-docs:start: scripts/repo/sdk-docs.mjs writes this block from openapi.json -->

## Platforms and endpoints

The API has 404 endpoints. The SDK has a typed method for 31 of them, and `client.request` calls the rest with the same key, retries and errors. Each page below lists one platform's endpoints with their prices.

### Networks

| Network                                                                                                 | What you can read                                                                                                                                                                                                   | Typed methods | Endpoints |
| ------------------------------------------------------------------------------------------------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | ------------- | --------- |
| [Instagram](https://github.com/sieu-n/virev-sdk-python/blob/main/docs/instagram.md)                     | Creator, Post, Profile, Posts and reels, Story highlights, All story highlights, Post comments, Related accounts, Stories in a highlight, Profile from embed page and 29 more                                       | 2             | 40        |
| [Instagram DM](https://github.com/sieu-n/virev-sdk-python/blob/main/docs/instagram-dm.md)               | Send outreach and Check conversation                                                                                                                                                                                | 0             | 2         |
| [TikTok](https://github.com/sieu-n/virev-sdk-python/blob/main/docs/tiktok.md)                           | Creator, Video, Profile, Video transcript, Videos, Hashtag videos, Hashtag views and video count, Videos using a sound, Video search, Account search and 34 more                                                    | 2             | 45        |
| [YouTube](https://github.com/sieu-n/virev-sdk-python/blob/main/docs/youtube.md)                         | Channel, Video, Channel videos, Channel Shorts, Channel live streams, Channel playlists, Channel community posts, Community post, Playlist videos, Video search and 29 more                                         | 2             | 41        |
| [Meta Ads](https://github.com/sieu-n/virev-sdk-python/blob/main/docs/meta-ads.md)                       | Advertiser, Ad, Advertiser ads, Search ads, Advertiser suggestions, Ad reach and payer, Ad versions, Ad count, About an advertiser, Political ad targeting and 9 more                                               | 2             | 20        |
| [TikTok Shop](https://github.com/sieu-n/virev-sdk-python/blob/main/docs/tiktok-shop.md)                 | Product, Shop, Creator, TikTok Shop product search, TikTok Shop shop search, TikTok Shop category tree, TikTok Shop product, TikTok Shop product videos, TikTok Shop product creators, TikTok Shop shop and 13 more | 3             | 23        |
| [LinkedIn](https://github.com/sieu-n/virev-sdk-python/blob/main/docs/linkedin.md)                       | Person, Company, Post, Job, Member profile, Company with posts and stats, Open job count, Company jobs, Company by website, Company people and 15 more                                                              | 4             | 28        |
| [Facebook](https://github.com/sieu-n/virev-sdk-python/blob/main/docs/facebook.md)                       | Page, Post, Page photos, Page posts, Page reels, Page events, Group front page, Post comments, Comment replies, Video transcript and 31 more                                                                        | 2             | 43        |
| [Threads](https://github.com/sieu-n/virev-sdk-python/blob/main/docs/threads.md)                         | Person, Post, Profile, User posts, User replies, User reposts, User photos and videos, Post details, Post views, Post replies and 10 more                                                                           | 2             | 20        |
| [X (Twitter)](https://github.com/sieu-n/virev-sdk-python/blob/main/docs/x-twitter.md)                   | Person, Tweet, Tweet details, Tweet replies, Tweet thread, Tweet author, Profile, User tweets, Most liked tweets, User highlights and 21 more                                                                       | 2             | 31        |
| [Xiaohongshu](https://github.com/sieu-n/virev-sdk-python/blob/main/docs/xiaohongshu.md)                 | Creator, Note, Explore feed, Comment replies, Search suggestions, Hot searches, Note comments, Note transcript, Board notes, Search notes and 8 more                                                                | 2             | 20        |
| [Douyin](https://github.com/sieu-n/virev-sdk-python/blob/main/docs/douyin.md)                           | Creator, Video, Profile, Posts, Comments, Similar videos, Comment replies, Collection, Collections, Collection videos and 11 more                                                                                   | 2             | 22        |
| [Google Ads](https://github.com/sieu-n/virev-sdk-python/blob/main/docs/google-ads.md)                   | Advertiser ads, Ad, Advertiser, Advertiser search, Election ads, Election ad totals, Removed ads and Removed ad                                                                                                     | 0             | 8         |
| [LinkedIn Ad Library](https://github.com/sieu-n/virev-sdk-python/blob/main/docs/linkedin-ad-library.md) | Ad, Ad search, Company ads, Stored company ads and Stored ad                                                                                                                                                        | 0             | 5         |
| [TikTok Ad Library](https://github.com/sieu-n/virev-sdk-python/blob/main/docs/tiktok-ad-library.md)     | Top ads, Top ad, Top ad by second, Ad Library advertisers, Ad Library report and Ad Library totals                                                                                                                  | 0             | 6         |
| [Google Play](https://github.com/sieu-n/virev-sdk-python/blob/main/docs/google-play.md)                 | App reviews, Store charts, Search apps, Search suggestions, Developer's apps and Google Play app                                                                                                                    | 0             | 6         |
| [Google News](https://github.com/sieu-n/virev-sdk-python/blob/main/docs/google-news.md)                 | Google News search                                                                                                                                                                                                  | 0             | 1         |

### Tools

| Tool                                                                                                          | What it does                                                                                               | Typed methods | Endpoints |
| ------------------------------------------------------------------------------------------------------------- | ---------------------------------------------------------------------------------------------------------- | ------------- | --------- |
| [Web Search, Google and Bing](https://github.com/sieu-n/virev-sdk-python/blob/main/docs/web-search.md)        | Live Google and Bing organic results, one row per result.                                                  | 3             | 4         |
| [Creator Search, Find creators](https://github.com/sieu-n/virev-sdk-python/blob/main/docs/creator-search.md)  | Find creators and their posts in our index by words, niche, country, followers, engagement and brand work. | 0             | 3         |
| [Contacts, Find emails](https://github.com/sieu-n/virev-sdk-python/blob/main/docs/contacts.md)                | Emails, handles, websites and phones of a creator or brand, each with the page we found it on.             | 0             | 2         |
| [Datasets](https://github.com/sieu-n/virev-sdk-python/blob/main/docs/datasets.md)                             | Buy a list of creators or posts as CSV, JSON or NDJSON.                                                    | 0             | 6         |
| [Files, Delete files](https://github.com/sieu-n/virev-sdk-python/blob/main/docs/files.md)                     | Delete the files your calls saved to your workspace.                                                       | 0             | 1         |
| [Batch, Batch crawl API](https://github.com/sieu-n/virev-sdk-python/blob/main/docs/batch.md)                  | Run one call over a list of inputs as one job.                                                             | 0             | 10        |
| [Track](https://github.com/sieu-n/virev-sdk-python/blob/main/docs/track.md)                                   | Run a batch on a schedule and keep every run, so a follower count becomes a series.                        | 0             | 7         |
| [Crawl, Scrape a URL](https://github.com/sieu-n/virev-sdk-python/blob/main/docs/crawl.md)                     | Scrape any URL with `POST /v2/raw/crawl/web-scraping-api`.                                                 | 0             | 1         |
| [Crawl jobs, Job status and results](https://github.com/sieu-n/virev-sdk-python/blob/main/docs/crawl-jobs.md) | Check a job and download its results.                                                                      | 3             | 3         |
| [Account, Balance, usage and billing](https://github.com/sieu-n/virev-sdk-python/blob/main/docs/account.md)   | Read your organization's balance, usage and billing.                                                       | 0             | 6         |

## Typed methods

| Method                         | Endpoint                        | Use it to                                         | Parts                                                                                                                            |
| ------------------------------ | ------------------------------- | ------------------------------------------------- | -------------------------------------------------------------------------------------------------------------------------------- |
| `client.instagram.creator()`   | `GET /v2/instagram/creator`     | Vet a creator's stats, posts and email            | account, posts, followers, following, email, ai, similar, tagged, highlights, stories, about                                     |
| `client.instagram.post()`      | `GET /v2/instagram/post`        | Check how one post performed and who engaged      | post, comments, likers, shares, views                                                                                            |
| `client.tiktok.creator()`      | `GET /v2/tiktok/creator`        | Vet a creator's reach, videos and email           | account, posts, followers, following, email, playlists, reposts, stories, mentions, stats, live, collections, liked, transcripts |
| `client.tiktok.post()`         | `GET /v2/tiktok/post`           | Check how one video performed and why             | post, comments, transcript, related                                                                                              |
| `client.youtube.creator()`     | `GET /v2/youtube/creator`       | Get a channel's videos, stats and contact email   | account, posts, shorts, lives, email, stats, playlists, podcasts, releases, courses, featured_channels, community_posts, store   |
| `client.youtube.post()`        | `GET /v2/youtube/post`          | Check a video's comments, transcript and sponsors | post, comments, related, live_chat, transcript, subtitles, sponsors                                                              |
| `client.meta_ads.advertiser()` | `GET /v2/meta_ads/advertiser`   | See every ad a brand runs on Meta                 | advertiser, ads, about, targeting, ads_count, email                                                                              |
| `client.meta_ads.ad()`         | `GET /v2/meta_ads/ad`           | Study one ad's copy, creative and countries       | ad, audience, products, versions                                                                                                 |
| `client.tiktok_shop.product()` | `GET /v2/tiktok_shop/product`   | Check a product's price, sales and its sellers    | product, videos, creators                                                                                                        |
| `client.tiktok_shop.shop()`    | `GET /v2/tiktok_shop/shop`      | Size up a shop from its saved data                | shop, products, creators, videos                                                                                                 |
| `client.tiktok_shop.creator()` | `GET /v2/tiktok_shop/creator`   | See what a creator sells, from saved data         | creator, videos, email                                                                                                           |
| `client.linkedin.person()`     | `GET /v2/linkedin/person`       | Research a decision maker before you pitch        | profile                                                                                                                          |
| `client.linkedin.company()`    | `GET /v2/linkedin/company`      | Research a company's posts, hiring and ads        | account, posts, jobs, job_count, ads, people                                                                                     |
| `client.linkedin.post()`       | `GET /v2/linkedin/post`         | Read a post and its first 10 comments             | post, author                                                                                                                     |
| `client.linkedin.job()`        | `GET /v2/linkedin/job`          | Read one opening to spot buying signals           | job                                                                                                                              |
| `client.facebook.page()`       | `GET /v2/facebook/page`         | Research a Page's followers, posts and events     | page, posts, reels, photos, events, videos, albums, tagged_photos, about, followers, following, email                            |
| `client.facebook.post()`       | `GET /v2/facebook/post`         | Check one post and what people say                | post, comments, transcript, author, reactions, shares                                                                            |
| `client.threads.creator()`     | `GET /v2/threads/creator`       | Vet a person's reach and posts on Threads         | account, posts, replies, reposts, media, email, about                                                                            |
| `client.threads.post()`        | `GET /v2/threads/post`          | Check how one post did and who replied            | post, views, comments, thread, parents                                                                                           |
| `client.x.creator()`           | `GET /v2/x/creator`             | Vet a person's reach and tweets on X              | account, posts, top_posts, highlights, similar                                                                                   |
| `client.x.post()`              | `GET /v2/x/post`                | Check how one tweet did and who replied           | post, comments, thread, author, transcript, edits                                                                                |
| `client.xiaohongshu.creator()` | `GET /v2/xiaohongshu/creator`   | Vet a Xiaohongshu creator's reach and notes       | account                                                                                                                          |
| `client.xiaohongshu.note()`    | `GET /v2/xiaohongshu/note`      | Check how one note performed and who engaged      | note, comments                                                                                                                   |
| `client.douyin.creator()`      | `GET /v2/douyin/creator`        | Vet a Douyin creator's reach and videos           | account, posts                                                                                                                   |
| `client.douyin.post()`         | `GET /v2/douyin/post`           | Check how one video performed and who commented   | post, comments, related                                                                                                          |
| `client.search.google()`       | `GET /v2/search/google`         | See who ranks on Google for a keyword             |                                                                                                                                  |
| `client.search.bing()`         | `GET /v2/search/bing`           | See who ranks on Bing for a keyword               |                                                                                                                                  |
| `client.search.duckduckgo()`   | `GET /v2/search/duckduckgo`     | See who ranks on DuckDuckGo for a keyword         |                                                                                                                                  |
| `client.jobs.get()`            | `GET /v1/jobs/{job_id}`         | Read a crawl job                                  |                                                                                                                                  |
| `client.jobs.results()`        | `GET /v1/jobs/{job_id}/results` | Read a crawl job's results                        |                                                                                                                                  |
| `client.jobs.cancel()`         | `POST /v1/jobs/{job_id}/cancel` | Stop a crawl job                                  |                                                                                                                                  |

## Example notebooks

| Notebook                                                                                                                                              | What it shows                                                                        |
| ----------------------------------------------------------------------------------------------------------------------------------------------------- | ------------------------------------------------------------------------------------ |
| [examples/01_quickstart.ipynb](https://github.com/sieu-n/virev-sdk-python/blob/main/examples/01_quickstart.ipynb)                                     | Get started with the Virev Python SDK                                                |
| [examples/02_instagram_posts_and_comments.ipynb](https://github.com/sieu-n/virev-sdk-python/blob/main/examples/02_instagram_posts_and_comments.ipynb) | Instagram posts and comments with the Virev Python SDK                               |
| [examples/03_tiktok_creator_and_video.ipynb](https://github.com/sieu-n/virev-sdk-python/blob/main/examples/03_tiktok_creator_and_video.ipynb)         | Read a TikTok creator and one of their videos                                        |
| [examples/04_youtube_channel_and_video.ipynb](https://github.com/sieu-n/virev-sdk-python/blob/main/examples/04_youtube_channel_and_video.ipynb)       | Read a YouTube channel and one of its videos                                         |
| [examples/05_linkedin_company_research.ipynb](https://github.com/sieu-n/virev-sdk-python/blob/main/examples/05_linkedin_company_research.ipynb)       | Research a company on LinkedIn with the Virev Python SDK                             |
| [examples/06_meta_ads_library.ipynb](https://github.com/sieu-n/virev-sdk-python/blob/main/examples/06_meta_ads_library.ipynb)                         | Meta Ads: read a brand's ads from the Meta Ad Library                                |
| [examples/07_more_endpoints_with_request.ipynb](https://github.com/sieu-n/virev-sdk-python/blob/main/examples/07_more_endpoints_with_request.ipynb)   | Call any endpoint with client.request: Google, TikTok Shop, Facebook and Xiaohongshu |

[docs/README.md](https://github.com/sieu-n/virev-sdk-python/blob/main/docs/README.md) is the map of these pages, which describe version 0.7.0, and https://api.virev.ai/docs is the full API reference.

<!-- sdk-docs:end -->

## Set up a client

```python
from virev import Virev

client = Virev(api_key="kb_live_...")
```

With no `api_key`, the client reads `VIREV_API_KEY`. With no `base_url`, it reads `VIREV_BASE_URL` and then uses `https://api.virev.ai`. The client sets no timeout, because a read with `ai` can take about 30 s. Pass `timeout=60` to set one in seconds.

## Read a creator

Each platform has its own attribute, and each subject is one method named after its path. `client.instagram.creator` calls `GET /v2/instagram/creator`.

```python
answer = client.instagram.creator("nike", account=True, posts=20)

print(answer.account.full_name, answer.account.followers_count)
for post in answer.posts:
    print(post.posted_at, post.likes, post.caption)
print(answer.cost, answer.request_id)
```

The first argument takes a handle, an `@handle` or a profile link. A link can also go in `url=`, and an id such as TikTok's `sec_uid=` goes by its own name.

## Pick the parts

Each part of the answer is a named argument, and your editor lists them. True reads a part. A list part, such as `posts` or `followers`, takes a count of items. A part with settings takes the setting's word.

```python
client.instagram.creator("nike", account="post_count", posts=50, email="thorough")
```

With no part named, the call reads the subject's default parts (`account` and `posts` on a creator). The bill is the sum of the parts that answered.

Three more arguments set how parts are read:

- `raw=["posts"]` reads those parts as the platform sent them, and `raw=True` does so for every named part that has a raw form. Such a part is the platform's own dict, and a list part is a `Page` whose items are the network's own pages, typed `Dict[str, Any]`.
- `cached="live"` reads every part live, and `cached={"posts": "live"}` sets one part apart.
- `posts_since` and `posts_until` keep a dated list to a range and take a `date`, a `datetime` or a string such as `"2025-09-01"`. A `datetime` with no zone is read as UTC.

`callback_url` takes an HTTPS URL that gets a POST when a crawl job of the call ends, and `callback_authorization` is that POST's `Authorization` header, such as `"Bearer <your secret>"`. The client sends it as a header, never in the URL.

`files=["thumbnail", "video"]` saves those files of the answered items and links them under each item's `files`.

The API's own string form still works, and it is the same call:

```python
client.instagram.creator(handle="nike", include="account,posts:20")
```

Give the parts one way or the other. A call with both `include=` and part arguments raises `TypeError` before it sends anything.

## Read the answer

Every answer is an object. Each part you asked for is an attribute, each nested object is an object too, and `print(answer)` shows the fields that hold a value. The values here are invented:

```python
>>> answer
InstagramCreatorResponse(
    account=InstagramProfile(id='1234567890', username='nike', full_name='Example name', followers_count=1200, following_count=34, is_verified=True, is_private=False, …),
    posts=Page(20 InstagramPosts, has_more=True, next_cursor='cursor'),
    cost='$0.003834',
    request_id='req_example',
)
```

A count in an account or a post is named apart from the list it counts. `answer.account.posts_count` is the number of posts, and `answer.posts` is the list of posts you asked for. The same goes for `followers_count`, `following_count` and a post's `comments_count`. Instagram's `account` part leaves the post count out, so `posts_count` is None until you ask for `account="post_count"`. None never means zero.

`answer.cost`, `answer.balance` and `answer.request_id` come from `answer.meta`. Indexing reads the JSON as the API sent it, so `answer["data"]["account"]["followers"]` still works, and `to_dict()` returns that JSON. A field the API added after this version keeps its value, and `answer.account.<field>` reads it.

A failed part does not raise. Its attribute is None, `answer.errors` names it, and it is not billed.

```python
for error in answer.errors or []:
    print(error.part, error.code, error.message)
```

## Read a list item by item

A list part answers a `Page`: a list of its items with `has_more` and `next_cursor`. `next_page()` reads the next items with the same call, and `auto_paging_iter()` yields every item from that page on. Stop the loop when you have enough, because each call bills its items.

```python
posts = client.instagram.creator("nike", posts=50).posts
for post in posts.auto_paging_iter():
    print(post.id)
```

`creator_items` does the same in one call and takes one list part:

```python
for follower in client.instagram.creator_items("nike", followers=500):
    print(follower.username)
```

## Use pandas

`to_pandas()` turns a page into a DataFrame with one row per item and a `parent.child` column for each nested field. `virev.to_pandas(items)` does the same for what an `_items` method yields. pandas is not a dependency, so install it first.

```python
import virev

frame = client.instagram.creator("nike", posts=100).posts.to_pandas()
frame[["posted_at", "likes", "comments", "caption"]]

frame = virev.to_pandas(client.tiktok.creator_items("nike", followers=200))
```

## Read a long list as a job

A count past the most one call answers gives you the items that fit, and a crawl job reads the rest. The list's attribute holds those items, or is None when none came back, and `answer.crawl_jobs` names the job. When nothing but jobs came back, the call answers 202 with that answer. `auto_paging_iter()` and the `_items` methods yield the items that fit and then raise a `ValueError` that names the job. `next_page()` raises the same error.

```python
answer = client.instagram.creator("nike", posts=5000)
for job in answer.crawl_jobs or []:
    status = client.jobs.get(job.id)
    if status.data.status == "ready":
        results = client.jobs.results(job.id)
```

The client does not wait for the job, so poll `jobs.get` at the pace you want. `client.jobs.cancel(job_id)` stops a job. A job cancelled or failed while it ran bills the distinct items results_url answered while it ran, and nothing more. To keep its items, read results_url with partial reads before you cancel; once it stops, results_url answers its error.

## Handle errors

A non-2xx answer raises a `VirevError`, which has `status`, `code`, `message`, `request_id` and the raw `body`. Each common status has its own class. When a share link opens another kind than the call reads, `link_opens` says which, such as `account`; it is `None` on every other error.

| Status | Class                      |
| ------ | -------------------------- |
| 400    | `BadRequestError`          |
| 401    | `AuthenticationError`      |
| 402    | `InsufficientBalanceError` |
| 403    | `PermissionDeniedError`    |
| 404    | `NotFoundError`            |
| 429    | `RateLimitError`           |
| 5xx    | `ServerError`              |

```python
from virev import InsufficientBalanceError, NotFoundError, VirevError

try:
    client.instagram.creator("nike")
except NotFoundError:
    print("no such account")
except InsufficientBalanceError:
    print("top up at https://api.virev.ai/dashboard")
except VirevError as error:
    print(error.status, error.code, error.request_id)
```

The client retries a 429, a 500, 502, 503 or 504, and a failed connection up to `max_retries` times (2 by default). It waits the `Retry-After` seconds when the answer has them, else 0.5 s, then 1 s, with some jitter. A failed read is never billed, and every retry of a POST sends the same `Idempotency-Key`, so a batch or dataset is bought once. A start the API could not confirm answers `billing_unconfirmed`: a 503 when the call has a key, which the client retries, and a 409 when it has none. Pass `max_retries=0` to turn retries off.

## Call any other route

`client.request` calls any path and returns the parsed JSON.

```python
profile = client.request("GET", "/v2/stored/instagram/profile", {"handle": "nike"})
found = client.request(
    "POST",
    "/v2/contacts/find/fast",
    json={"handles": [{"platform": "instagram", "handle": "nike"}]},
)
```

To repeat a batch or a dataset buy yourself, such as after a crash or a timeout, pass your own `idempotency_key`. The same key with the same order answers the first batch and is not charged again.

```python
order_id = "creators-2026-12-26"
batch = client.request(
    "POST",
    "/v2/batch",
    json={"endpoint": "/v2/instagram/creator", "inputs": ["nike", "adidas"]},
    idempotency_key=order_id,
)
```

## Types

Every method, argument and answer is typed from the OpenAPI document, so an editor completes `answer.account.` and flags `email="deep"`. Import the answer classes from `virev.types`:

```python
from virev.types import InstagramCreatorResponse, InstagramPost
```

## Regenerate the code

`src/virev/_generated.py` is generated from `openapi.json`, a trimmed copy of the API's OpenAPI document. Do not edit it by hand. The methods' parts come from each subject's `x-parts` list, and the answer classes from its answer schema, so a new part or field needs only a new generation.

```sh
python3 scripts/generate.py                  # fetch the document VIREV_OPENAPI_URL names, trim it, regenerate
python3 scripts/generate.py --from-snapshot  # regenerate from the committed openapi.json
```

The tables between the `sdk-docs` markers in this README and every page under `docs/` are written from the same `openapi.json` in Virev's main repository, which keeps it once for both SDKs in `packages/virev-sdk-shared`, so edit it there. The answers in `tests/fixtures/answers.json` are invented from it, and the notebooks under `examples/` keep no outputs, so run a cell to see its answer.

## Run the tests

```sh
uv run --frozen pytest -q
```

`tests/conftest.py` writes `src/virev/_generated.py` from `openapi.json` before the tests import it.
