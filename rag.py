
from pathlib import Path
import re
import math
from collections import Counter


RUNBOOK_DIR = Path("runbooks")


def load_runbooks():
    documents = []

    for file_path in RUNBOOK_DIR.glob("*.md"):
        content = file_path.read_text(encoding="utf-8")

        documents.append({
            "content": content,
            "source": file_path.name
        })

    return documents


def tokenize(text):
    return re.findall(r"\b[a-zA-Z]+\b", text.lower())


def calculate_similarity(query, document):
    query_words = Counter(tokenize(query))
    document_words = Counter(tokenize(document))

    common_words = set(query_words) & set(document_words)

    dot_product = sum(
        query_words[word] * document_words[word]
        for word in common_words
    )

    query_magnitude = math.sqrt(
        sum(value ** 2 for value in query_words.values())
    )

    document_magnitude = math.sqrt(
        sum(value ** 2 for value in document_words.values())
    )

    if query_magnitude == 0 or document_magnitude == 0:
        return 0.0

    return dot_product / (
        query_magnitude * document_magnitude
    )


def search_runbooks(query):
    documents = load_runbooks()

    if not documents:
        raise ValueError("No runbooks found!")

    results = []

    for document in documents:
        score = calculate_similarity(
            query,
            document["content"]
        )

        results.append({
            "source": document["source"],
            "content": document["content"],
            "score": score
        })

    results.sort(
        key=lambda item: item["score"],
        reverse=True
    )

    print("\n===== RAG SEARCH RESULTS =====")
    print("Search Query:", query)
    print("Runbooks loaded:", len(documents))

    print("\n===== DEBUG SCORES =====")

    for result in results:
        print(
            result["source"],
            "->",
            round(result["score"], 4)
        )

    print("\n===== TOP MATCHING RUNBOOKS =====")

    for result in results[:2]:
        print("\nSource:", result["source"])
        print("Similarity Score:", round(result["score"], 4))
        print("Content:")
        print(result["content"])


if __name__ == "__main__":
    search_runbooks("Database connection failed")
