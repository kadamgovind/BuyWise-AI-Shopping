import os
from typing import List, Dict

from app.services.serp_service import search_products


# ✅ Clean URL (VERY IMPORTANT)
def clean_url(url: str) -> str:
    try:
        if "google.com/url" in url:
            return url.split("q=")[-1].split("&")[0]
        return url
    except:
        return url


# ✅ Affiliate Link Generator (FIXED)
def generate_affiliate_link(url: str) -> str:
    try:
        if "amazon" in url:
            return url + ("&tag=youramazonid" if "?" in url else "?tag=youramazonid")
        elif "flipkart" in url:
            return url + ("&affid=yourflipkartid" if "?" in url else "?affid=yourflipkartid")
        return url
    except:
        return url


# ✅ Price convert (string → int)
def parse_price(price):
    try:
        return int(str(price).replace("₹", "").replace(",", "").strip())
    except:
        return 0


# ✅ Fallback Data
def get_fallback_products() -> List[Dict]:
    return [
        {
            "title": "iQOO Z6 5G",
            "price": "₹17999",
            "rating": 4.3,
            "link": "https://www.amazon.in/",
            "thumbnail": "",
            "source": "Amazon"
        }
    ]


# ✅ Scraper Hook
def enrich_with_scraper(product: Dict) -> Dict:
    product["reviews_count"] = 1000
    product["features"] = ["5000mAh Battery", "5G", "Fast Charging"]
    return product


# ✅ MAIN FUNCTION 🔥
def get_products(query: str) -> List[Dict]:
    try:
        # 🔥 Smart query (IMPORTANT)
        optimized_query = f"{query} site:amazon.in OR site:flipkart.com"

        # 🔍 SERP API
        products = search_products(optimized_query)

        if not products:
            products = get_fallback_products()

        enriched_products = []

        for p in products:
            clean_link = clean_url(p.get("link", ""))

            product = {
                "title": p.get("title"),
                "price": parse_price(p.get("price")),
                "rating": float(p.get("rating", 0)),
                "link": generate_affiliate_link(clean_link),
                "thumbnail": p.get("thumbnail"),
                "source": p.get("source"),
                "score": 0
            }

            product = enrich_with_scraper(product)

            enriched_products.append(product)

        return enriched_products

    except Exception as e:
        print("❌ Error:", str(e))
        return get_fallback_products()