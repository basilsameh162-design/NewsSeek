
import time
import csv
import re
from pathlib import Path

from rank_bm25 import BM25Okapi


# Project paths
PROJECT_ROOT = Path(__file__).resolve().parents[2]
DATASET_FILE = PROJECT_ROOT / "data" / "sample" / "news_articles.csv"


def tokenize(text):
    """
    Convert text into lowercase words.
    """
    return re.findall(r"\b[a-z0-9]+\b", text.lower())


def load_articles():
    """
    Load news articles from the CSV dataset.
    """
    articles = []

    with open(DATASET_FILE, "r", encoding="utf-8") as file:
        reader = csv.DictReader(file)

        for row in reader:
            articles.append(row)

    return articles


def build_search_index(articles):
    """
    Build separate BM25 indexes for titles and contents.
    """
    title_documents = []
    content_documents = []

    for article in articles:
        title_documents.append(tokenize(article["title"]))
        content_documents.append(tokenize(article["content"]))

    title_bm25 = BM25Okapi(title_documents)
    content_bm25 = BM25Okapi(content_documents)

    return title_bm25, content_bm25


def search_articles(query, articles, title_bm25, content_bm25, top_k=10):
    """
    Rank articles using separate title and content BM25 scores.
    Titles receive a higher weight.
    Exact phrase matches receive an additional bonus.
    """

    start_time = time.perf_counter()

    query_tokens = tokenize(query)

    if not query_tokens:
        return []

    title_scores = title_bm25.get_scores(query_tokens)
    content_scores = content_bm25.get_scores(query_tokens)

    results = []

    normalized_query = " ".join(query.lower().split())

    for index, article in enumerate(articles):

        title = article["title"].lower()
        content = article["content"].lower()

        # Give titles a higher weight
        score = (
            2.0 * float(title_scores[index])
            + float(content_scores[index])
        )

        # Phrase matching bonus
        if normalized_query in title:
            score += 3.0

        elif normalized_query in content:
            score += 1.0

        if score > 0:
            results.append({
                "article": article,
                "score": score
            })

    results.sort(
        key=lambda result: result["score"],
        reverse=True
    )

    elapsed_time = time.perf_counter() - start_time

    print(f"Search Time: {elapsed_time:.6f} seconds")

    return results[:top_k]


def main():
    print("Loading NewsSeek dataset...")

    articles = load_articles()

    print(f"Loaded {len(articles)} articles.")

    print("Building BM25 search index...")

    title_bm25, content_bm25 = build_search_index(articles)

    print("Search engine is ready!")

    while True:
        query = input("\nEnter search query (or type exit): ").strip()

        if query.lower() == "exit":
            print("Goodbye!")
            break

        if not query:
            print("Please enter a search query.")
            continue

        results = search_articles(
            query,
            articles,
            title_bm25,
            content_bm25,
            top_k=10
        )

        if not results:
            print("No results found.")
            continue

        print(f"\nTop {len(results)} results:\n")

        for rank, result in enumerate(results, start=1):
            article = result["article"]

            print(f"{rank}. {article['title']}")
            print(f"   Category: {article['category']}")
            print(f"   Date: {article['date']}")
            print(f"   BM25 + Phrase Score: {result['score']:.4f}")
            print(f"   Content: {article['content'][:200]}...")
            print()


if __name__ == "__main__":
    main()
