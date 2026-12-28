from ddgs import DDGS


def web_search(query: str, max_results: int = 5):
    """
    Search the web for external information.

    Args:
        query: Search query.
        max_results: Maximum number of results.

    Returns:
        Dictionary containing search results.
    """

    if not query or not query.strip():
        return {
            "success": False,
            "query": query,
            "results": [],
            "error": "Search query cannot be empty."
        }

    try:
        search_results = DDGS().text(
            query,
            max_results=max_results
        )

        results = []

        for item in search_results:
            results.append({
                "title": item.get("title", ""),
                "url": item.get("href", ""),
                "snippet": item.get("body", "")
            })

        return {
            "success": True,
            "query": query,
            "total_results": len(results),
            "results": results
        }

    except Exception as error:
        return {
            "success": False,
            "query": query,
            "results": [],
            "error": str(error)
        }


if __name__ == "__main__":
    import json

    print("Testing Enterprise Web Search")
    print("=" * 45)

    test_query = "enterprise artificial intelligence knowledge management"

    output = web_search(test_query)

    print(json.dumps(output, indent=4))