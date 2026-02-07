import feedparser
import pandas as pd 

def get_entries(feed_url):

    feed= feedparser.parse(feed_url)

    return feed.entries, feed;

def get_articles(entries, feed):
    articles = []

    for entry in entries:
        article = {
            "article_id": entry.get("link") or entry.get("id", ""),
            "title": entry.get("title", ""),
            "content": entry.get("summary", ""),
            "timestamp": entry.get("published", ""),
            "source": feed.feed.get("title", "")
        }

        articles.append(article)

    return articles

def parse_as_csv(articles, index):
    df = pd.DataFrame(articles)
    file_name = f"articles_{index}.csv"

    df.to_csv(file_name, index=True)

    """
    entry keys
    dict_keys(['title', 'title_detail', 'links', 'link', 'summary', 'summary_detail', 'tags', 'published', 'published_parsed', 'id', 'guidislink', 'media_content', 'media_credit', 'credit', 'authors', 'author', 'author_detail', 'updated', 'updated_parsed'])"""

    """
    article_id
    title
    content
    timestamp
    source
    """

def open_txt(file_path):
    try:
        with open(file_path, "r", encoding="utf-8") as f:
            for i, line in enumerate(f):
                print(line)
                feed_entries, feed = get_entries(line)
                articles = get_articles(feed_entries, feed)
                parse_as_csv(articles, i)

    except FileNotFoundError as e:
        print(e)
        print("Error, file was not found, please check path and name")
    except IsADirectoryError as e:
        print(e)
        print("Error, unable to pass directories into the file parser")

if __name__ == "__main__":
    file_path = "news_articles.txt"
    open_txt(file_path)