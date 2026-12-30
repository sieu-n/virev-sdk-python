# TikTok Shop API for Python

[All docs](README.md) · [API reference](https://api.virev.ai/docs) · [README](../README.md)

TikTok Shop: `/v2/tiktok_shop/product` for one product and `/v2/tiktok_shop/shop` for one shop and `/v2/tiktok_shop/creator` for one creator. `include` picks what comes back, and each part bills on its own.

Install it with `pip install virev` and set `VIREV_API_KEY` to your key from https://api.virev.ai/dashboard/keys.

```python
from virev import Virev

client = Virev()  # reads VIREV_API_KEY
```

## Typed methods

Each method takes the subject first and each part of the answer as a named argument, and answers typed objects.

### Product: `client.tiktok_shop.product()`

`GET /v2/tiktok_shop/product`. Check a product's price, sales and its sellers.

One TikTok Shop product: pick its details, the videos that sell it and the creators behind them. When our copy of the product is over 24 hours old, or we have none, it reads TikTok Shop. When that read takes over 4 seconds, the call answers our older copy at the saved price, with its date in each part's `fetched_at` in `meta.parts`. Send `cached=live` to always wait. Prices and sales values are what TikTok shows without a login (`price_basis` says `logged_out`), often higher than what buyers pay.

To read one product alone by its id, call [GET /v2/stored/tiktok_shop/product](https://api.virev.ai/docs/tiktok-shop-product-api) with `cached=live`, $0.16 per 1,000 calls.

A list part takes a count, such as `videos:200`.

This call takes no `Idempotency-Key`. Sending it again is a new call: it reads again and is charged again.

```python
answer = client.tiktok_shop.product("1731267109549150873", product=True, videos=20)
```

| Input                            | What it takes                                                                                            |
| -------------------------------- | -------------------------------------------------------------------------------------------------------- |
| `product_id`, the first argument | The product's numeric id or its page link, such as `https://shop.tiktok.com/us/pdp/1731267109549150873`. |
| `url`                            | A link instead of `product_id`, read the same way.                                                       |

With no part named, the call reads `product` and `videos`. Each part bills on its own, and a part that fails is not billed.

| Part       | Argument       | What it reads                                                                                                                                                        | Price                                             | Items a call |
| ---------- | -------------- | -------------------------------------------------------------------------------------------------------------------------------------------------------------------- | ------------------------------------------------- | ------------ |
| `product`  | `product=True` | Product details. Title, price, each variant with its stock, rating with the reviews per star, units sold, category and the shop that sells it.                       | $0.0001 from saved data, $0.00016 when read live  |              |
| `videos`   | `videos=100`   | Videos that sell it. The TikTok videos that sell the product, most played first, each with its creator, plays, likes, comments and TikTok's paid or affiliate label. | $0.001 per 1,000 videos, billed as 100 at least   |              |
| `creators` | `creators=100` | Creators. The creators whose videos sell the product, most selling videos first, each with followers, videos and plays.                                              | $0.001 per 1,000 creators, billed as 100 at least |              |

| Argument | What it does                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                 |
| -------- | ---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| `cached` | How old a saved read may be. `live` always reads live, `auto` (default) answers a read saved in the last 24 hours and reads live past that, `cache_only` answers saved reads only. Under `auto`, when the account part’s live read cannot finish, it answers the newest record we stored of any age, with that record’s `fetched_at`, the failure in `live_error` and our last store time in `stored_at`. It applies to every part, the AI profile too. A raw part answers the saved copy of what the network sent, under the same rule, and the email part keeps a find for 21 days under `auto`. `<part>@<cached>` in `include` sets one part apart, such as `posts@live`. |
| `files`  | A comma list of files to save for the included parts: `thumbnail`, `image`, `video`. Each item links its saved files under `files`. Each saved file’s link stops working at the Unix time in its `e` parameter, so download the files you keep. Leave this parameter out to use the platform links instead.                                                                                                                                                                                                                                                                                                                                                                  |
| `region` | Read from an address in this country. Optional. A two-letter ISO 3166-1 code in any case; TikTok Shop products are read only in US, GB, SG, MY, TH, VN, PH, ID, MX, JP, so another code answers 400. The product is read in that market from a proxy address there. Left out, a product we hold is read in its own market, and anything else in US.                                                                                                                                                                                                                                                                                                                          |
| `cursor` | The `next_cursor` of an earlier answer, with `include` naming that one list.                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                 |

`client.tiktok_shop.product_items()` yields each item of one list part, such as `videos=500`, across as many calls as it needs.

### Shop: `client.tiktok_shop.shop()`

`GET /v2/tiktok_shop/shop`. Size up a shop from its saved data.

One shop on TikTok Shop: pick its details, products, creators and videos. It answers the data we last saved, and each part's `fetched_at` in `meta.parts` says when we read it. Most saved TikTok Shop data was last read weeks ago. `updated_at` on each product and shop, and `last_seen_at` on each video and creator, say when. To read a shop's products now, use the [live shop products](https://api.virev.ai/docs/tiktok-shop-seller-live-products-api), or the [product call](https://api.virev.ai/docs/tiktok-shop-product-api) with `cached=live`. Prices and sales values are what TikTok shows without a login (`price_basis` says `logged_out`), often higher than what buyers pay.

A list part takes a count, such as `products:200`.

This call takes no `Idempotency-Key`. Sending it again is a new call: it reads again and is charged again.

```python
answer = client.tiktok_shop.shop("7495993271965420185", shop=True, products=20)
```

| Input                           | What it takes                                                                                                               |
| ------------------------------- | --------------------------------------------------------------------------------------------------------------------------- |
| `seller_id`, the first argument | The shop's numeric seller id or its store link, such as `https://www.tiktok.com/shop/store/hismile-us/7495993271965420185`. |
| `url`                           | A link instead of `seller_id`, read the same way.                                                                           |

With no part named, the call reads `shop` and `products`. Each part bills on its own, and a part that fails is not billed.

| Part       | Argument       | What it reads                                                                                                                                                                          | Price                                             | Items a call |
| ---------- | -------------- | -------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | ------------------------------------------------- | ------------ |
| `shop`     | `shop=True`    | Shop details. Name, logo, rating, followers, business name and address, units sold and top products.                                                                                   | $0.0001 from saved data, $0.00035 when read live  |              |
| `products` | `products=100` | Products. The products of the shop we have read, most sold first, each with its price, rating and units sold. `on_sell_product_count` in the `shop` part says how many it has on sale. | $0.001 per 1,000 products, billed as 100 at least |              |
| `creators` | `creators=100` | Creators. The creators of the selling videos we have read, most selling videos first, each with followers, videos and plays.                                                           | $0.001 per 1,000 creators, billed as 100 at least |              |
| `videos`   | `videos=100`   | Selling videos. The selling videos we have read, most played first, each with its creator, plays, likes, comments and TikTok's paid or affiliate label.                                | $0.001 per 1,000 videos, billed as 100 at least   |              |

| Argument | What it does                                                                                                                                                                                                                                                                                                |
| -------- | ----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| `files`  | A comma list of files to save for the included parts: `thumbnail`, `image`, `video`. Each item links its saved files under `files`. Each saved file’s link stops working at the Unix time in its `e` parameter, so download the files you keep. Leave this parameter out to use the platform links instead. |
| `region` | Read from an address in this country. Optional. A two-letter ISO 3166-1 code in any case; TikTok Shop's shops are read only in US, GB, so another code answers 400.                                                                                                                                         |
| `cursor` | The `next_cursor` of an earlier answer, with `include` naming that one list.                                                                                                                                                                                                                                |

`client.tiktok_shop.shop_items()` yields each item of one list part, such as `products=500`, across as many calls as it needs.

### Creator: `client.tiktok_shop.creator()`

`GET /v2/tiktok_shop/creator`. See what a creator sells, from saved data.

One TikTok creator who sells on TikTok Shop: pick what they sell, the videos that sell it and their business email. All but the email is the data we last saved, and each part's `fetched_at` in `meta.parts` says when we read it. Most saved TikTok Shop data was last read weeks ago. `updated_at` on each product and shop, and `last_seen_at` on each video and creator, say when. To read TikTok Shop now, use the [live product search](https://api.virev.ai/docs/tiktok-shop-live-product-search-api), or the [product call](https://api.virev.ai/docs/tiktok-shop-product-api) with `cached=live`. Prices and sales values are what TikTok shows without a login (`price_basis` says `logged_out`), often higher than what buyers pay.

A list part takes a count, such as `videos:200`, and `email:thorough` also reads linked accounts and guessed sites, within about 30 s.

This call takes no `Idempotency-Key`. Sending it again is a new call: it reads again and is charged again.

```python
answer = client.tiktok_shop.creator("elfyeah", creator=True, videos=20)
```

| Input                        | What it takes                                                                                                         |
| ---------------------------- | --------------------------------------------------------------------------------------------------------------------- |
| `handle`, the first argument | The creator's TikTok username or profile link. Type `elfyeah`, `@elfyeah` or paste `https://www.tiktok.com/@elfyeah`. |
| `url`                        | A link instead of `handle`, read the same way.                                                                        |
| `uid`                        | The creator's numeric TikTok user id.                                                                                 |

With no part named, the call reads `creator` and `videos`. Each part bills on its own, and a part that fails is not billed.

| Part      | Argument                                             | What it reads                                                                                                                                                                                                                                                                                                | Price                                           | Items a call |
| --------- | ---------------------------------------------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------ | ----------------------------------------------- | ------------ |
| `creator` | `creator=True`                                       | Creator details. Name, avatar, followers, likes and video count, with the shops and products their videos sell.                                                                                                                                                                                              | $0.0001                                         |              |
| `videos`  | `videos=100`                                         | Selling videos. The creator's videos that sell a TikTok Shop product, most played first, each with plays, likes, comments and TikTok's paid or affiliate label.                                                                                                                                              | $0.001 per 1,000 videos, billed as 100 at least |              |
| `email`   | `email=True` or `email="fast"` or `email="thorough"` | Email. The best business email we find for the account, from its bio, links and sibling accounts. An answer with no email is not billed. With no email and a `run.partial_reason`, the search is not finished, because some pages were not read yet. Call again in about 30 seconds or use `email:thorough`. | $0.0200                                         |              |

| Argument | What it does                                                                                                                                                                                                                                                                                                |
| -------- | ----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| `files`  | A comma list of files to save for the included parts: `thumbnail`, `image`, `video`. Each item links its saved files under `files`. Each saved file’s link stops working at the Unix time in its `e` parameter, so download the files you keep. Leave this parameter out to use the platform links instead. |
| `cursor` | The `next_cursor` of an earlier answer, with `include` naming that one list.                                                                                                                                                                                                                                |

`client.tiktok_shop.creator_items()` yields each item of one list part, such as `videos=500`, across as many calls as it needs.

## More endpoints

TikTok Shop products, shops, creators and the videos that sell them, with lifetime units sold. The product, product videos and product creators calls read the product from TikTok Shop when our last read of it is missing or older than 24 hours, and `cached` changes that. The live product search and the live shop products, category products, product reviews, similar products, video products and creator recent products calls read TikTok the same way. Every other call answers the TikTok Shop reads we saved and never reads TikTok Shop. `meta.source` is `live` for a read made for the call and `db` for saved data, and `meta.fetched_at` says when the data was read. A miss answers 404 and is not billed.

`client.request` calls each of these with the same key, retries and errors, and returns the JSON answer.

| Endpoint                                             | What it reads                         | Use it to                                   | Price                     |
| ---------------------------------------------------- | ------------------------------------- | ------------------------------------------- | ------------------------- |
| `GET /v2/stored/tiktok_shop/products`                | TikTok Shop product search            | Search the TikTok Shop products we saved    | $0.10 per 1,000 calls     |
| `GET /v2/stored/tiktok_shop/shops`                   | TikTok Shop shop search               | Search the shops we saved by name           | $0.10 per 1,000 calls     |
| `GET /v2/stored/tiktok_shop/categories`              | TikTok Shop category tree             | Pick a product category to search in        | Free                      |
| `GET /v2/stored/tiktok_shop/product`                 | TikTok Shop product                   | Check a product's sales, ratings and videos | $0.10 per 1,000 calls     |
| `GET /v2/stored/tiktok_shop/product/videos`          | TikTok Shop product videos            | See which videos sell a product             | $0.10 per 1,000 calls     |
| `GET /v2/stored/tiktok_shop/product/creators`        | TikTok Shop product creators          | Find creators who sell a product            | $0.10 per 1,000 calls     |
| `GET /v2/stored/tiktok_shop/shop`                    | TikTok Shop shop                      | Check one shop's numbers from saved data    | $0.10 per 1,000 calls     |
| `GET /v2/stored/tiktok_shop/shop/products`           | TikTok Shop shop products             | List the products we saved for a shop       | $0.10 per 1,000 calls     |
| `GET /v2/stored/tiktok_shop/shop/creators`           | TikTok Shop shop creators             | Find saved creators who sell for a shop     | $0.10 per 1,000 calls     |
| `GET /v2/stored/tiktok_shop/shop/videos`             | TikTok Shop shop videos               | Review saved videos that sell for a shop    | $0.10 per 1,000 calls     |
| `GET /v2/stored/tiktok_shop/creator`                 | TikTok Shop creator                   | Vet a creator's sales from saved data       | $0.10 per 1,000 calls     |
| `GET /v2/stored/tiktok_shop/creator/videos`          | TikTok Shop creator videos            | Review a creator's saved selling videos     | $0.10 per 1,000 calls     |
| `GET /v2/stored/tiktok_shop/category/products`       | TikTok Shop category products         | See what sells in one category today        | $0.0054 per 1,000 results |
| `GET /v2/stored/tiktok_shop/product/reviews`         | TikTok Shop product reviews           | Read what buyers say about a product        | $0.24 per 1,000 calls     |
| `GET /v2/stored/tiktok_shop/product/similar`         | TikTok Shop similar products          | Find products like the one you pick         | $0.26 per 1,000 calls     |
| `GET /v2/stored/tiktok_shop/video/products`          | TikTok Shop products a video sells    | See which products a video sells            | $0.13 per 1,000 calls     |
| `GET /v2/stored/tiktok_shop/creator/recent-products` | Products of a creator's recent videos | See what a creator sells right now          | $0.7500 per 1,000 pages   |
| `GET /v2/stored/tiktok_shop/products/live`           | TikTok Shop live product search       | Search TikTok Shop itself for any words     | $0.0130 per 1,000 results |
| `GET /v2/stored/tiktok_shop/shop/products/live`      | TikTok Shop live shop products        | Catch a shop's newest products              | $0.0064 per 1,000 results |
| `GET /v2/stored/tiktok_shop/product/price-history`   | TikTok Shop product price history     | Follow a product's price and stock by day   | $0.10 per 1,000 calls     |

```python
data = client.request("GET", "/v2/stored/tiktok_shop/products", {"q": "lip oil", "region": "US", "sort": "sold_count", "order": "desc", "items": "10"})
```
