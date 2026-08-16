from serpapi import GoogleSearch
import os

def search_products(query):
    params = {
        "engine": "google",
        "q": query,
        "api_key": os.getenv("SERP_API_KEY")
    }

    search = GoogleSearch(params)
    results = search.get_dict()

    products = []

    if "shopping_results" in results:
        for item in results["shopping_results"]:
            products.append({
                "title": item.get("title"),
                "price": item.get("price"),
                "link": item.get("link"),
                "source": item.get("source"),
                "thumbnail": item.get("thumbnail"),
                "rating": item.get("rating", 0)
            })

    return products