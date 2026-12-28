import json
import re
from pathlib import Path


# Locate the knowledge base file
BASE_DIR = Path(__file__).resolve().parent.parent
KNOWLEDGE_FILE = BASE_DIR / "knowledge_base" / "knowledge.json"


def knowledge_search(query: str, max_results: int = 5):
    """
    Search the internal enterprise knowledge base.

    Args:
        query: Employee's search question.
        max_results: Maximum number of results to return.

    Returns:
        Dictionary containing matching knowledge records.
    """

    if not query or not query.strip():
        return {
            "success": False,
            "query": query,
            "results": [],
            "error": "Search query cannot be empty."
        }

    try:
        with open(KNOWLEDGE_FILE, "r", encoding="utf-8") as file:
            documents = json.load(file)

        # Convert query into searchable keywords
        query_words = set(re.findall(r"\b\w+\b", query.lower()))

        # Ignore common words that do not help retrieval
        stop_words = {
            "what", "when", "where", "why", "how",
            "is", "are", "the", "a", "an", "of",
            "to", "for", "in", "on", "can", "i",
            "my", "do", "does", "about", "please"
        }

        query_words -= stop_words

        if not query_words:
            return {
                "success": True,
                "query": query,
                "results": [],
                "message": "No useful search keywords found."
            }

        results = []

        for document in documents:
            searchable_text = (
                document["category"] + " " +
                document["title"] + " " +
                document["content"]
            ).lower()

            document_words = set(
                re.findall(r"\b\w+\b", searchable_text)
            )

            matching_words = query_words.intersection(document_words)

            if matching_words:
                score = len(matching_words) / len(query_words)

                results.append({
                    "id": document["id"],
                    "category": document["category"],
                    "title": document["title"],
                    "content": document["content"],
                    "relevance_score": round(score, 2)
                })

        # Sort by relevance, highest first
        results.sort(
            key=lambda item: item["relevance_score"],
            reverse=True
        )

        return {
            "success": True,
            "query": query,
            "total_results": len(results),
            "results": results[:max_results]
        }

    except FileNotFoundError:
        return {
            "success": False,
            "query": query,
            "results": [],
            "error": "Knowledge base file was not found."
        }

    except (json.JSONDecodeError, KeyError, TypeError) as error:
        return {
            "success": False,
            "query": query,
            "results": [],
            "error": f"Knowledge base error: {error}"
        }


if __name__ == "__main__":
    import json

    print("Testing Enterprise Knowledge Search")
    print("=" * 45)

    test_query = "What is the work from home policy?"

    search_results = knowledge_search(test_query)

    print(json.dumps(search_results, indent=4))