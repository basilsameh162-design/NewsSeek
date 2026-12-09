
import csv
from pathlib import Path
from datasets import load_dataset

DATASET_NAME = "haoxianc/adhamelkomy_news-classification-and-analysis-using-nlp"
NUMBER_OF_ARTICLES = 5000

OUTPUT_FILE = (
    Path(__file__).resolve().parent
    / "sample"
    / "news_articles.csv"
)


def main():
    print("Loading news dataset...")

    dataset = load_dataset(
        DATASET_NAME,
        split="train",
        streaming=True
    )

    OUTPUT_FILE.parent.mkdir(parents=True, exist_ok=True)

    seen_titles = set()
    seen_contents = set()
    count = 0
    duplicates = 0

    with open(OUTPUT_FILE, "w", newline="", encoding="utf-8") as file:
        writer = csv.DictWriter(
            file,
            fieldnames=["id", "title", "content", "category", "date"]
        )

        writer.writeheader()

        for article in dataset:
            title = str(article.get("Headline", "")).strip()
            content = str(article.get("Content", "")).strip()

            title_key = " ".join(title.casefold().split())
            content_key = " ".join(content.casefold().split())

            if not title_key or not content_key:
                continue

            if title_key in seen_titles or content_key in seen_contents:
                duplicates += 1
                continue

            seen_titles.add(title_key)
            seen_contents.add(content_key)

            writer.writerow({
                "id": count + 1,
                "title": title,
                "content": content,
                "category": str(article.get("News Categories", "")),
                "date": article.get("Date", "")
            })

            count += 1

            if count % 500 == 0:
                print(f"Collected {count} unique articles...")

            if count >= NUMBER_OF_ARTICLES:
                break

    print(f"\nUnique articles: {count}")
    print(f"Duplicates skipped: {duplicates}")
    print(f"Saved to: {OUTPUT_FILE}")


if __name__ == "__main__":
    main()
