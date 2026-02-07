Here’s how you can learn *exactly* what keys and attributes are available in a feed parsed with **feedparser** — and where to find official documentation about it.

---

## 📘 1. Official Feedparser Documentation

The canonical source for all the attributes, methods, and details is the **official feedparser docs** hosted on Read the Docs.

👉 **Main documentation (with examples & reference):**
➡️ [https://feedparser.readthedocs.io/en/latest/](https://feedparser.readthedocs.io/en/latest/) ([feedparser.readthedocs.io][1])

That page includes:

✅ How to parse feeds (`parse()`)
✅ What `feed` (metadata) contains
✅ What `entries` (articles) contain
✅ How Atom and RSS differ
✅ How dates, links, summaries, and content are exposed
✅ And more reference sections

This is the most authoritative place to explore everything about `feedparser` including fields you might not have seen yet. ([feedparser.readthedocs.io][1])

---

## 🔍 2. Typical Keys You’ll See

Feedparser represents feeds using a dictionary-like object:

### **Top-level keys in the parsed feed object**

Example:

```python
feed = feedparser.parse(url)
print(feed.keys())
```

This typically includes:

* `feed` — metadata about the feed (title, link etc)
* `entries` — list of articles
* `status` — HTTP status code
* `version` — RSS or Atom version
* `encoding` — text encoding
* other HTTP metadata like `etag`, `headers` ([dev.meetgor.com][2])

---

## 📄 3. Common Feed Metadata (`feed`)

Inside `feed.feed` you’ll often find:

* `title`
* `link`
* `description` or `subtitle`
* `updated` / `updated_parsed`
* image or icon (if provided)
* additional fields depending on the feed format (RSS vs Atom) ([scrapeops.io][3])

Use:

```python
print(feed.feed.keys())
```

---

## 📰 4. Common Article Attributes (`entries`)

Each article item in the feed is a dictionary-like object.

Common keys you might see include:

**Basic article fields**

* `title`
* `link`
* `id` (a unique identifier/guid)
* `published` (string)
* `published_parsed` (tuple)
* `summary`
* `summary_detail`
* `tags`
* `authors` / `author` / `author_detail`
* `links` / `content` (Atom may include this) ([meetgor.com][4])

Example of inspecting keys:

```python
print(feed.entries[0].keys())
```

This will show you everything that particular feed provides.

---

## 📌 5. Things to Note

### Not all feeds have all fields

RSS feeds from different publishers include different elements. For example:

* Some have `content`, some only have `summary`
* Some include images, some don’t
* Some include author info, some don’t

So always access with a safe pattern like:

```python
entry.get("author", "")
```

rather than assuming it exists. ([groups.google.com][5])

### Extra article content

* Atom feeds may have a `content` list with multiple pieces
  (e.g., full article content plus summary). ([pythonhosted.org][6])

---

## 🧪 Quick Exploratory Tip

When you’re debugging a new feed, run:

```python
feed = feedparser.parse(url)
print(feed.keys())
print(feed.feed.keys())
print(feed.entries[0].keys())
```

This *lists all the available fields* for that particular feed so you can pick what you need.

---

## 📌 Summary of Where to Learn More

| Resource                            | What It Shows                                                                      |
| ----------------------------------- | ---------------------------------------------------------------------------------- |
| Official docs on Read the Docs      | Full reference and examples of RSS & Atom parsing ([feedparser.readthedocs.io][1]) |
| Inspecting keys in Python           | Practical way to discover fields *in your specific feed*                           |
| Community tutorials & blog examples | Helpful for usage patterns and real combinations                                   |

---

If you want, I can show you *exactly how to inspect and normalize fields* so that no matter what feed you use — you can always extract the information you care about consistently. Just let me know!

[1]: https://feedparser.readthedocs.io/?utm_source=chatgpt.com "Feedparser - Read the Docs"
[2]: https://dev.meetgor.com/techstructive-blog/python-feedparser/?utm_source=chatgpt.com "Feedparser: Python package for reading RSS feeds - Meet Gor"
[3]: https://scrapeops.io/python-web-scraping-playbook/feedparser/?utm_source=chatgpt.com "FeedParser Guide - Parse RSS, Atom & RDF Feeds With Python | ScrapeOps"
[4]: https://www.meetgor.com/python-feedparser/?utm_source=chatgpt.com "Feedparser: Python package for reading RSS feeds | Meet Gor"
[5]: https://groups.google.com/g/comp.lang.python/c/86TUDuX5KCE?utm_source=chatgpt.com "how to test attribute existence of feedparser objects"
[6]: https://pythonhosted.org/feedparser/reference-entry-content.html?utm_source=chatgpt.com "entries[i].content — feedparser 5.2.0 documentation"
