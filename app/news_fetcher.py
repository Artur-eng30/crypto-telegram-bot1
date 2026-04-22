import feedparser


async def get_news():
    url = "https://cointelegraph.com/rss"
    feed = feedparser.parse(url)

    news_list = []

    for entry in feed.entries[:5]:
        news_list.append({
            "title": entry.title,
            "url": entry.link
        })

    return news_list