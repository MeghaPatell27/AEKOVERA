import feedparser

RSS_URL = "https://news.google.com/rss/search?q=CPG"

def get_latest_news():

    feed = feedparser.parse(RSS_URL)

    article = feed.entries[0]

    return {
        "title": article.title,
        "summary": article.summary,
        "link": article.link
    }