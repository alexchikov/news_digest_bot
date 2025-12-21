import feedparser
import aiohttp
from typing import List, Dict


async def fetch_rss(url: str, limit: int = 10) -> List[Dict]:
    try:
        async with aiohttp.ClientSession() as session:
            async with session.get(url) as resp:
                if resp.status != 200:
                    return []
                text = await resp.text()
                feed = feedparser.parse(text)
                items = []
                for entry in feed.entries[:limit]:
                    items.append({
                        "title": entry.title,
                        "link": entry.link,
                        "summary": getattr(entry, "summary", "") or ""
                    })
                return items
    except Exception as e:
        print(f"[ERROR] fetch_rss {url}: {e}")
        return []
