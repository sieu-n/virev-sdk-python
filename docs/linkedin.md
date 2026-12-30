# LinkedIn API for Python

[All docs](README.md) · [API reference](https://api.virev.ai/docs) · [README](../README.md)

LinkedIn: `/v2/linkedin/person` for one person and `/v2/linkedin/company` for one company and `/v2/linkedin/post` for one post and `/v2/linkedin/job` for one job. `include` picks what comes back, and each part bills on its own.

Install it with `pip install virev` and set `VIREV_API_KEY` to your key from https://api.virev.ai/dashboard/keys.

```python
from virev import Virev

client = Virev()  # reads VIREV_API_KEY
```

## Typed methods

Each method takes the subject first and each part of the answer as a named argument, and answers typed objects.

### Person: `client.linkedin.person()`

`GET /v2/linkedin/person`. Research a decision maker before you pitch.

One LinkedIn member's public profile.

```python
answer = client.linkedin.person("ilse-brightwater", profile=True)
```

| Input                        | What it takes                                                                                                                            |
| ---------------------------- | ---------------------------------------------------------------------------------------------------------------------------------------- |
| `handle`, the first argument | The person's LinkedIn name from their profile link, such as `ilse-brightwater` from linkedin.com/in/ilse-brightwater, or the whole link. |
| `url`                        | A link instead of `handle`, read the same way.                                                                                           |

With no part named, the call reads `profile`. Each part bills on its own, and a part that fails is not billed.

| Part      | Argument       | What it reads                                                                                                                                                                                                                                                                                                                                                                               | Price    | Items a call |
| --------- | -------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | -------- | ------------ |
| `profile` | `profile=True` | Profile. Name, headline, location, about, followers, connections and current company, then every section the public page shows, such as experience, education, languages, certifications and honors, and up to 20 similar profiles. LinkedIn hides experience and education on most profiles. `hidden_sections` then names them, and `school` still gives the one school most of them show. | $0.00036 |              |

| Argument | What it does                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                 |
| -------- | ---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| `cached` | How old a saved read may be. `live` always reads live, `auto` (default) answers a read saved in the last 24 hours and reads live past that, `cache_only` answers saved reads only. Under `auto`, when the account part’s live read cannot finish, it answers the newest record we stored of any age, with that record’s `fetched_at`, the failure in `live_error` and our last store time in `stored_at`. It applies to every part, the AI profile too. A raw part answers the saved copy of what the network sent, under the same rule, and the email part keeps a find for 21 days under `auto`. `<part>@<cached>` in `include` sets one part apart, such as `posts@live`. |

### Company: `client.linkedin.company()`

`GET /v2/linkedin/company`. Research a company's posts, hiring and ads.

One LinkedIn company: pick its details, posts, jobs, ads and people.

A list part takes a count, such as `jobs:200`.

This call takes no `Idempotency-Key`. Sending it again is a new call: it reads again, is charged again, and starts another job for a list too long for one call.

```python
answer = client.linkedin.company("microsoft", account=True, posts=True)
```

| Input                        | What it takes                                                                                                               |
| ---------------------------- | --------------------------------------------------------------------------------------------------------------------------- |
| `handle`, the first argument | The company's LinkedIn name from its page link, such as `microsoft` from linkedin.com/company/microsoft, or the whole link. |
| `url`                        | A link instead of `handle`, read the same way.                                                                              |

With no part named, the call reads `account` and `posts`. Each part bills on its own, and a part that fails is not billed.

| Part        | Argument         | What it reads                                                                                                                                                                                                                                                  | Price                                              | Items a call                                   |
| ----------- | ---------------- | -------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | -------------------------------------------------- | ---------------------------------------------- |
| `account`   | `account=True`   | Company details. Name, tagline, about, industry, headquarters, offices, website, followers, size, type, specialties, products, cover picture and similar companies.                                                                                            | $0.00019                                           |                                                |
| `posts`     | `posts=True`     | Posts and stats. Every post the public page shows, newest first, with posting cadence, engagement and format figures.                                                                                                                                          | $0.00029                                           |                                                |
| `jobs`      | `jobs=100`       | Open jobs. The jobs the company has open, in LinkedIn's relevance order.                                                                                                                                                                                       | $0.017 per 1,000 distinct jobs, at least 5 a call  | 20 by default, up to 390 a call, more as a job |
| `job_count` | `job_count=True` | Open job count. How many jobs the company has open worldwide; `rounded_counts` names `count` when LinkedIn shows only a floor, such as 1,000+.                                                                                                                 | $0.00036                                           |                                                |
| `ads`       | `ads=100`        | Ads. The company's ads in the LinkedIn Ad Library. This is usually the slowest part of the call. When you need the rest sooner, ask for ads in a call of its own.                                                                                              | $0.013 per 1,000 distinct ads, at least 5 a call   | 20 by default, up to 216 a call, more as a job |
| `people`    | `people=100`     | People. People who work at the company, with no LinkedIn login. The first page is the people the company page names, and later pages come from web search, so `match` says how sure each row is and `total` is LinkedIn's stated count, not the rows returned. | $0.18 per 1,000 distinct people, at least 5 a call | 30 by default, up to 90 a call, more as a job  |

| Argument                 | What it does                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                 |
| ------------------------ | ---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| `cached`                 | How old a saved read may be. `live` always reads live, `auto` (default) answers a read saved in the last 24 hours and reads live past that, `cache_only` answers saved reads only. Under `auto`, when the account part’s live read cannot finish, it answers the newest record we stored of any age, with that record’s `fetched_at`, the failure in `live_error` and our last store time in `stored_at`. It applies to every part, the AI profile too. A raw part answers the saved copy of what the network sent, under the same rule, and the email part keeps a find for 21 days under `auto`. `<part>@<cached>` in `include` sets one part apart, such as `posts@live`. |
| `cursor`                 | The `next_cursor` of an earlier answer, with `include` naming that one list.                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                 |
| `jobs_since`             | Keep `jobs` to items on or after this date: `2025-09-01` or an RFC3339 time with a zone. The read ends at the count or this date, whichever it reaches first.                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                |
| `jobs_until`             | Keep `jobs` to items on or before this date; `2025-09-30` covers that whole day in UTC. On a list that sends only an age label, such as "3 weeks ago", both dates read the newest date the label allows.                                                                                                                                                                                                                                                                                                                                                                                                                                                                     |
| `jobs_date_posted`       | For `jobs`. Keep only jobs posted in the last `day`, `week` or `month`. Leave it empty for jobs of any age.                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                  |
| `jobs_experience_level`  | For `jobs`. Keep only jobs at these seniority levels, comma-separated, such as `entry,associate`. `mid_senior` is the level LinkedIn calls Mid-Senior. The call opens each listed job to read its level, up to 100 jobs or 13 seconds a call, so an answer can hold few jobs or none and a cursor to read on. A job whose posting names no level is left out.                                                                                                                                                                                                                                                                                                                |
| `jobs_job_type`          | For `jobs`. Keep only jobs with these contract types, comma-separated, such as `full_time,contract`. The call opens each listed job to read its type, up to 100 jobs or 13 seconds a call, so an answer can hold few jobs or none and a cursor to read on.                                                                                                                                                                                                                                                                                                                                                                                                                   |
| `jobs_easy_apply`        | For `jobs`. `true` keeps only jobs you apply to inside LinkedIn with its Easy Apply button, not on the employer's own site. The default `false` keeps every job.                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                             |
| `jobs_sort_by`           | For `jobs`. `relevance`, the default, answers the jobs in LinkedIn's order, its best matches first. `recent` puts the jobs this call read in order of their day, newest first. LinkedIn's public search lists no jobs by date, so send `since` to read only new ones.                                                                                                                                                                                                                                                                                                                                                                                                        |
| `ads_since`              | Keep `ads` to items on or after this date: `2025-09-01` or an RFC3339 time with a zone. The read ends at the count or this date, whichever it reaches first.                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                 |
| `ads_until`              | Keep `ads` to items on or before this date; `2025-09-30` covers that whole day in UTC. On a list that sends only an age label, such as "3 weeks ago", both dates read the newest date the label allows.                                                                                                                                                                                                                                                                                                                                                                                                                                                                      |
| `ads_keyword`            | For `ads`. Keep only ads that match these words.                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                             |
| `ads_payer`              | For `ads`. Keep only ads paid for by a name that holds this text, as Paid for by shows it.                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                   |
| `ads_countries`          | For `ads`. Keep only ads shown in these countries, as two-letter country codes, comma-separated, such as `US,GB`. Leave it empty for ads in any country.                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                     |
| `ads_impressions_min`    | For `ads`. Keep only ads shown at least this many times. LinkedIn shows this only for ads in the EU and Brazil, so the list holds only those.                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                |
| `ads_impressions_max`    | For `ads`. Keep only ads shown at most this many times. LinkedIn shows this only for ads in the EU and Brazil, so the list holds only those.                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                 |
| `ads_targeting_includes` | For `ads`. Keep only ads that target people by these kinds of facts, comma-separated, such as `job,company`. LinkedIn shows this only for ads in the EU and Brazil, so the list holds only those.                                                                                                                                                                                                                                                                                                                                                                                                                                                                            |
| `ads_targeting_excludes` | For `ads`. Keep only ads that exclude people by these kinds of facts, comma-separated, such as `company`. An ad that does not use a kind at all is left out too, and one that both targets and excludes by it stays. LinkedIn shows this only for ads in the EU and Brazil, so the list holds only those.                                                                                                                                                                                                                                                                                                                                                                    |
| `ads_sort`               | For `ads`. The order of the ads: newest first, or oldest first. newest when not sent.                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                        |
| `callback_url`           | An HTTPS URL that gets a POST when a crawl job this call started ends, with the job and its cost. It applies to each list whose rest runs as a job; a call that starts none ignores it. Send the POST’s Authorization in the `Callback-Authorization` header. This call takes no `Idempotency-Key`, so sending it again is a new call: it is charged again and starts its own jobs.                                                                                                                                                                                                                                                                                          |
| `callback_authorization` | The `Authorization` header of the POST to `callback_url`, such as `Bearer <your secret>`. The client sends it in the `Callback-Authorization` header, never in the URL.                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                      |

`client.linkedin.company_items()` yields each item of one list part, such as `jobs=500`, across as many calls as it needs.

### Post: `client.linkedin.post()`

`GET /v2/linkedin/post`. Read a post and its first 10 comments.

One LinkedIn post with its author, counts and up to 10 first comments.

```python
answer = client.linkedin.post("https://www.linkedin.com/posts/openai_openai-bio-bug-bounty-activity-7481413628601229312-Lbc7", post=True)
```

| Input                     | What it takes                                                                                                                                                                                                           |
| ------------------------- | ----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| `url`, the first argument | The post's link from its Copy link to post menu or the address bar, such as https://www.linkedin.com/posts/openai_openai-bio-bug-bounty-activity-7481413628601229312-Lbc7. The long number in the link works alone too. |
| `id`                      | The post's activity ID.                                                                                                                                                                                                 |

With no part named, the call reads `post`. Each part bills on its own, and a part that fails is not billed.

| Part     | Argument      | What it reads                                                                                                                       | Price    | Items a call |
| -------- | ------------- | ----------------------------------------------------------------------------------------------------------------------------------- | -------- | ------------ |
| `post`   | `post=True`   | Post details. Text, date, author, reactions, comment count, pictures with their alt text, video and up to 10 of the first comments. | $0.00034 |              |
| `author` | `author=True` | Author profile. The company or member profile that published the post.                                                              | $0.00019 |              |

| Argument | What it does                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                 |
| -------- | ---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| `cached` | How old a saved read may be. `live` always reads live, `auto` (default) answers a read saved in the last 24 hours and reads live past that, `cache_only` answers saved reads only. Under `auto`, when the account part’s live read cannot finish, it answers the newest record we stored of any age, with that record’s `fetched_at`, the failure in `live_error` and our last store time in `stored_at`. It applies to every part, the AI profile too. A raw part answers the saved copy of what the network sent, under the same rule, and the email part keeps a find for 21 days under `auto`. `<part>@<cached>` in `include` sets one part apart, such as `posts@live`. |

### Job: `client.linkedin.job()`

`GET /v2/linkedin/job`. Read one opening to spot buying signals.

One LinkedIn job posting.

```python
answer = client.linkedin.job("4502605825", job=True)
```

| Input                    | What it takes                                                                                                   |
| ------------------------ | --------------------------------------------------------------------------------------------------------------- |
| `id`, the first argument | The job's link, such as https://www.linkedin.com/jobs/view/4502605825/, or the number at its end, `4502605825`. |
| `url`                    | A link instead of `id`, read the same way.                                                                      |

With no part named, the call reads `job`. Each part bills on its own, and a part that fails is not billed.

| Part  | Argument   | What it reads                                                                                               | Price   | Items a call |
| ----- | ---------- | ----------------------------------------------------------------------------------------------------------- | ------- | ------------ |
| `job` | `job=True` | Job details. Title, description, criteria, applicants and company. A closed job answers with `closed` true. | $0.0003 |              |

| Argument | What it does                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                 |
| -------- | ---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| `cached` | How old a saved read may be. `live` always reads live, `auto` (default) answers a read saved in the last 24 hours and reads live past that, `cache_only` answers saved reads only. Under `auto`, when the account part’s live read cannot finish, it answers the newest record we stored of any age, with that record’s `fetched_at`, the failure in `live_error` and our last store time in `stored_at`. It applies to every part, the AI profile too. A raw part answers the saved copy of what the network sent, under the same rule, and the email part keeps a find for 21 days under `auto`. `<part>@<cached>` in `include` sets one part apart, such as `posts@live`. |

## More endpoints

Company pages, members, posts and jobs at `/v2/raw/linkedin/<op>`, plus stored reads. Ads are under LinkedIn Ad Library.

`client.request` calls each of these with the same key, retries and errors, and returns the JSON answer.

| Endpoint                                 | What it reads                | Use it to                                       | Price                     |
| ---------------------------------------- | ---------------------------- | ----------------------------------------------- | ------------------------- |
| `GET /v2/raw/linkedin/profile`           | Member profile               | Check a person's role, company and reach        | $0.36 per 1,000 calls     |
| `GET /v2/raw/linkedin/company`           | Company                      | Check a company's size, industry and site       | $0.19 per 1,000 calls     |
| `GET /v2/raw/linkedin/company_full`      | Company with posts and stats | Gauge a company's posting rhythm and engagement | $0.29 per 1,000 calls     |
| `GET /v2/raw/linkedin/company_job_count` | Open job count               | Spot companies that are hiring fast             | $0.36 per 1,000 calls     |
| `GET /v2/raw/linkedin/company_jobs`      | Company jobs                 | List a company's open roles                     | $0.0170 per 1,000 results |
| `GET /v2/raw/linkedin/company_by_domain` | Company by website           | Match your customer list to LinkedIn pages      | $0.74 per 1,000 calls     |
| `GET /v2/raw/linkedin/company_people`    | Company people               | List the people who work at a company           | $0.1800 per 1,000 results |
| `GET /v2/raw/linkedin/search_jobs`       | Job search                   | Find companies hiring for a role                | $0.0160 per 1,000 results |
| `GET /v2/raw/linkedin/search_location`   | Place lookup                 | Get the place id a job search needs             | $0.24 per 1,000 calls     |
| `GET /v2/raw/linkedin/search_industry`   | Industry lookup              | Get the industry ids a job search needs         | $0.10 per 1,000 calls     |
| `GET /v2/raw/linkedin/company_posts`     | Company posts                | See what a company posts and what works         | $0.2900 per 1,000 posts   |
| `GET /v2/raw/linkedin/profile_posts`     | Member posts                 | Read a person's posts before you reach out      | $0.3500 per 1,000 posts   |
| `GET /v2/raw/linkedin/post_transcript`   | Post transcript              | Read what is said in a LinkedIn video           | $0.34 per 1,000 calls     |
| `GET /v2/raw/linkedin/article`           | Article                      | Read a whole LinkedIn article and its replies   | $0.18 per 1,000 calls     |
| `GET /v2/raw/linkedin/job`               | Job                          | Read a job's details and applicant count        | $0.30 per 1,000 calls     |
| `GET /v2/raw/linkedin/post`              | Post                         | Read a post's reactions and first comments      | $0.34 per 1,000 calls     |
| `GET /v2/stored/linkedin/company`        | Stored company               | Look up a saved company instantly               | $0.10 per 1,000 calls     |
| `GET /v2/stored/linkedin/company/posts`  | Stored company posts         | Browse a company's saved posts                  | $0.10 per 1,000 calls     |
| `GET /v2/stored/linkedin/company/jobs`   | Stored company jobs          | Track a company's hiring over time              | $0.10 per 1,000 calls     |
| `GET /v2/stored/linkedin/member`         | Stored member                | Look up a saved person's profile instantly      | $0.10 per 1,000 calls     |
| `GET /v2/stored/linkedin/member/posts`   | Stored member posts          | Browse a person's saved posts                   | $0.10 per 1,000 calls     |
| `GET /v2/stored/linkedin/post`           | Stored post                  | Look up a saved post's stats instantly          | $0.10 per 1,000 calls     |
| `GET /v2/stored/linkedin/post/comments`  | Stored post comments         | Read a post's saved comments without waiting    | $0.10 per 1,000 calls     |
| `GET /v2/stored/linkedin/job`            | Stored job                   | Look up a saved job opening                     | $0.10 per 1,000 calls     |

```python
data = client.request("GET", "/v2/raw/linkedin/profile", {"handle": "ilse-brightwater"})
```
