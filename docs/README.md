# Virev Python SDK docs

One page per platform or tool of the Virev Social Data API, generated from the API's OpenAPI document for version 0.7.0 of the SDK. `pip install virev` installs the SDK, and [the README](../README.md) shows how to set up a client.

### Networks

| Network                                       | What you can read                                                                                                                                                                                                   | Typed methods | Endpoints |
| --------------------------------------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | ------------- | --------- |
| [Instagram](instagram.md)                     | Creator, Post, Profile, Posts and reels, Story highlights, All story highlights, Post comments, Related accounts, Stories in a highlight, Profile from embed page and 29 more                                       | 2             | 40        |
| [Instagram DM](instagram-dm.md)               | Send outreach and Check conversation                                                                                                                                                                                | 0             | 2         |
| [TikTok](tiktok.md)                           | Creator, Video, Profile, Video transcript, Videos, Hashtag videos, Hashtag views and video count, Videos using a sound, Video search, Account search and 34 more                                                    | 2             | 45        |
| [YouTube](youtube.md)                         | Channel, Video, Channel videos, Channel Shorts, Channel live streams, Channel playlists, Channel community posts, Community post, Playlist videos, Video search and 29 more                                         | 2             | 41        |
| [Meta Ads](meta-ads.md)                       | Advertiser, Ad, Advertiser ads, Search ads, Advertiser suggestions, Ad reach and payer, Ad versions, Ad count, About an advertiser, Political ad targeting and 9 more                                               | 2             | 20        |
| [TikTok Shop](tiktok-shop.md)                 | Product, Shop, Creator, TikTok Shop product search, TikTok Shop shop search, TikTok Shop category tree, TikTok Shop product, TikTok Shop product videos, TikTok Shop product creators, TikTok Shop shop and 13 more | 3             | 23        |
| [LinkedIn](linkedin.md)                       | Person, Company, Post, Job, Member profile, Company with posts and stats, Open job count, Company jobs, Company by website, Company people and 15 more                                                              | 4             | 28        |
| [Facebook](facebook.md)                       | Page, Post, Page photos, Page posts, Page reels, Page events, Group front page, Post comments, Comment replies, Video transcript and 31 more                                                                        | 2             | 43        |
| [Threads](threads.md)                         | Person, Post, Profile, User posts, User replies, User reposts, User photos and videos, Post details, Post views, Post replies and 10 more                                                                           | 2             | 20        |
| [X (Twitter)](x-twitter.md)                   | Person, Tweet, Tweet details, Tweet replies, Tweet thread, Tweet author, Profile, User tweets, Most liked tweets, User highlights and 21 more                                                                       | 2             | 31        |
| [Xiaohongshu](xiaohongshu.md)                 | Creator, Note, Explore feed, Comment replies, Search suggestions, Hot searches, Note comments, Note transcript, Board notes, Search notes and 8 more                                                                | 2             | 20        |
| [Douyin](douyin.md)                           | Creator, Video, Profile, Posts, Comments, Similar videos, Comment replies, Collection, Collections, Collection videos and 11 more                                                                                   | 2             | 22        |
| [Google Ads](google-ads.md)                   | Advertiser ads, Ad, Advertiser, Advertiser search, Election ads, Election ad totals, Removed ads and Removed ad                                                                                                     | 0             | 8         |
| [LinkedIn Ad Library](linkedin-ad-library.md) | Ad, Ad search, Company ads, Stored company ads and Stored ad                                                                                                                                                        | 0             | 5         |
| [TikTok Ad Library](tiktok-ad-library.md)     | Top ads, Top ad, Top ad by second, Ad Library advertisers, Ad Library report and Ad Library totals                                                                                                                  | 0             | 6         |
| [Google Play](google-play.md)                 | App reviews, Store charts, Search apps, Search suggestions, Developer's apps and Google Play app                                                                                                                    | 0             | 6         |
| [Google News](google-news.md)                 | Google News search                                                                                                                                                                                                  | 0             | 1         |

### Tools

| Tool                                                | What it does                                                                                               | Typed methods | Endpoints |
| --------------------------------------------------- | ---------------------------------------------------------------------------------------------------------- | ------------- | --------- |
| [Web Search, Google and Bing](web-search.md)        | Live Google and Bing organic results, one row per result.                                                  | 3             | 4         |
| [Creator Search, Find creators](creator-search.md)  | Find creators and their posts in our index by words, niche, country, followers, engagement and brand work. | 0             | 3         |
| [Contacts, Find emails](contacts.md)                | Emails, handles, websites and phones of a creator or brand, each with the page we found it on.             | 0             | 2         |
| [Datasets](datasets.md)                             | Buy a list of creators or posts as CSV, JSON or NDJSON.                                                    | 0             | 6         |
| [Files, Delete files](files.md)                     | Delete the files your calls saved to your workspace.                                                       | 0             | 1         |
| [Batch, Batch crawl API](batch.md)                  | Run one call over a list of inputs as one job.                                                             | 0             | 10        |
| [Track](track.md)                                   | Run a batch on a schedule and keep every run, so a follower count becomes a series.                        | 0             | 7         |
| [Crawl, Scrape a URL](crawl.md)                     | Scrape any URL with `POST /v2/raw/crawl/web-scraping-api`.                                                 | 0             | 1         |
| [Crawl jobs, Job status and results](crawl-jobs.md) | Check a job and download its results.                                                                      | 3             | 3         |
| [Account, Balance, usage and billing](account.md)   | Read your organization's balance, usage and billing.                                                       | 0             | 6         |

## Example notebooks

| Notebook                                                                                            | What it shows                                                                        |
| --------------------------------------------------------------------------------------------------- | ------------------------------------------------------------------------------------ |
| [examples/01_quickstart.ipynb](../examples/01_quickstart.ipynb)                                     | Get started with the Virev Python SDK                                                |
| [examples/02_instagram_posts_and_comments.ipynb](../examples/02_instagram_posts_and_comments.ipynb) | Instagram posts and comments with the Virev Python SDK                               |
| [examples/03_tiktok_creator_and_video.ipynb](../examples/03_tiktok_creator_and_video.ipynb)         | Read a TikTok creator and one of their videos                                        |
| [examples/04_youtube_channel_and_video.ipynb](../examples/04_youtube_channel_and_video.ipynb)       | Read a YouTube channel and one of its videos                                         |
| [examples/05_linkedin_company_research.ipynb](../examples/05_linkedin_company_research.ipynb)       | Research a company on LinkedIn with the Virev Python SDK                             |
| [examples/06_meta_ads_library.ipynb](../examples/06_meta_ads_library.ipynb)                         | Meta Ads: read a brand's ads from the Meta Ad Library                                |
| [examples/07_more_endpoints_with_request.ipynb](../examples/07_more_endpoints_with_request.ipynb)   | Call any endpoint with client.request: Google, TikTok Shop, Facebook and Xiaohongshu |

https://api.virev.ai/docs is the full API reference.
