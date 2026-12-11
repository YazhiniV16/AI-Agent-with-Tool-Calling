
from tools.web_search import web_search

query = "Latest Python features"

results = web_search(query, max_results=5)

print("\nWEB SEARCH RESULTS\n")

if isinstance(results, dict) and "error" in results:

    print(results["error"])

else:

    for index, result in enumerate(results, start=1):

        print(f"\nResult {index}")

        print("Title:", result["title"])

        print("URL:", result["url"])

        print("Description:", result["snippet"])

        print("-" * 50)
