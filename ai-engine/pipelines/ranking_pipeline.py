def clean_price(price):
    """
    Convert price string like '₹14,999' → 14999 (int)
    """
    if not price:
        return 0

    try:
        price = str(price).replace("₹", "").replace(",", "").strip()
        return float(price)
    except:
        return 0


def rank_products(products):
    ranked_products = []

    for p in products:
        score = 0

        # 🟢 Rating Score (Max 100)
        rating = p.get("rating", 0)
        if rating:
            score += float(rating) * 20   # 5⭐ = 100

        # 🟢 Price Score (Lower price = better)
        price = clean_price(p.get("price"))

        if price > 0:
            if price < 10000:
                score += 30
            elif price < 15000:
                score += 20
            elif price < 20000:
                score += 10

        # 🟢 Reviews Score (if available)
        reviews = p.get("reviews", 0)
        if reviews:
            if reviews > 10000:
                score += 30
            elif reviews > 1000:
                score += 20
            elif reviews > 100:
                score += 10

        # 🟢 Source Trust (Flipkart / Amazon boost)
        source = str(p.get("source", "")).lower()

        if "amazon" in source:
            score += 15
        elif "flipkart" in source:
            score += 12
        elif "meesho" in source:
            score += 8

        # 🟢 Title relevance (basic AI feel)
        title = str(p.get("title", "")).lower()

        if "5g" in title:
            score += 10
        if "amoled" in title:
            score += 10
        if "snapdragon" in title or "dimensity" in title:
            score += 10

        # Final score
        p["score"] = score
        ranked_products.append(p)

    # 🔥 Sort descending
    ranked_products.sort(key=lambda x: x["score"], reverse=True)

    return ranked_products