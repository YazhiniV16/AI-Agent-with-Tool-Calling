
from ddgs import DDGS


def web_search(query, max_results=5):
    """
    Search the internet and return relevant results.
    """

    try:
        search_engine = DDGS()

        results = search_engine.text(
            query,
            max_results=max_results
        )

        search_results = []

        for result in results:

            search_results.append({
                "title": result.get("title"),
                "url": result.get("href", ""),
                "snippet": result.get("body")
            })

        return search_results

    except Exception as e:

        return {
            "error": f"Web search failed: {str(e)}"
        }
