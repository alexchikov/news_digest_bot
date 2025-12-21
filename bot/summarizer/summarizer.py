import asyncio
import re
from typing import List, Dict
from sklearn.feature_extraction.text import TfidfVectorizer
from bot.summarizer.utils import fetch_rss


def calculate_weight(news_list: List[Dict]) -> List[Dict]:
    corpus = [re.sub(r'\s+', ' ', n['title'] + " " + n.get('summary', "")) for n in news_list]

    if not corpus:
        return news_list

    vectorizer = TfidfVectorizer(stop_words='english')
    X = vectorizer.fit_transform(corpus)
    scores = X.sum(axis=1).A1

    for i, news in enumerate(news_list):
        news['weight'] = float(scores[i])

    return sorted(news_list, key=lambda x: x['weight'], reverse=True)


async def summarize_user_news(sources: List[str], top_n: int = 5) -> List[Dict]:
    all_news = []
    for source in sources:
        news = await fetch_rss(source, limit=10)
        all_news.extend(news)

    weighted_news = calculate_weight(all_news)
    return weighted_news[:top_n]


async def main():
    user_sources = [
        "https://meduza.io/rss/all",
        "https://feeds.bbci.co.uk/russian/rss.xml"
    ]
    summary = await summarize_user_news(user_sources, top_n=10)
    for n in summary:
        print(f"{n['title']} ({n['weight']:.2f})\n{n['link']}\n")


if __name__ == "__main__":
    asyncio.run(main())
