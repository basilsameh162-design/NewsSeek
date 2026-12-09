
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
    Build a BM25 index from article titles and contents.
    """
    documents = []

    for article in articles:
        text = article["title"] + " " + article["content"]
        documents.append(tokenize(text))

    bm25 = BM25Okapi(documents)

    return bm25, documents


def search_articles(query, articles, bm25, top_k=10):
    """
    Search articles and rank them using BM25.
    Exact phrase matches receive an additional ranking bonus.
    """
    query_tokens = tokenize(query)

    if not query_tokens:
        return []

    scores = bm25.get_scores(query_tokens)

    results = []

    normalized_query = " ".join(query.lower().split())

    for index, article in enumerate(articles):
        title = article["title"].lower()
        content = article["content"].lower()

        score = float(scores[index])

        # Phrase-Aware Ranking extension
        full_text = title + " " + content

        if normalized_query in full_text:
            score += 2.0


        if score > 0:
            results.append({
                "article": article,
                "score": score
            })

    results.sort(
        key=lambda result: result["score"],
        reverse=True
    )

    return results[:top_k]


def main():
    print("Loading NewsSeek dataset...")

    articles = load_articles()

    print(f"Loaded {len(articles)} articles.")

    print("Building BM25 search index...")

    bm25, documents = build_search_index(articles)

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
            bm25,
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
