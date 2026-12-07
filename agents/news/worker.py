
import json
import os
import urllib.parse
import urllib.request
import xml.etree.ElementTree as ET

# 1. Receive task
task = json.loads(os.environ.get("TASK_JSON", "{}"))

topic = task.get("topic", "technology")
limit = max(1, min(int(task.get("limit", 5)), 10))


# 2. Fetch news using Google News RSS
def fetch_news(topic, limit):

    params = {
        "q": topic,
        "hl": "en-IN",
        "gl": "IN",
        "ceid": "IN:en"
    }

    url = (
        "https://news.google.com/rss/search?"
        + urllib.parse.urlencode(params)
    )

    request = urllib.request.Request(
        url,
        headers={"User-Agent": "Mozilla/5.0"}
    )

    with urllib.request.urlopen(request, timeout=20) as response:
        xml_data = response.read()

    # 3. Parse RSS XML response
    root = ET.fromstring(xml_data)

    articles = []

    for item in root.findall(".//item")[:limit]:

        source = item.find("source")

        articles.append({
            "title": item.findtext("title"),
            "source": source.text if source is not None else None,
            "published": item.findtext("pubDate"),
            "url": item.findtext("link")
        })

    return articles


# 4. Execute task
try:
    articles = fetch_news(topic, limit)

    result = {
        "agent": "news",
        "status": "completed",
        "topic": topic,
        "count": len(articles),
        "articles": articles
    }

except Exception as e:
    result = {
        "agent": "news",
        "status": "failed",
        "error": str(e)
    }


# 5. Return JSON
print(json.dumps(result, indent=2))

