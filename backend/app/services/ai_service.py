from groq import Groq
import os
from dotenv import load_dotenv
import json

load_dotenv()

client = Groq(api_key=os.getenv("GROQ_API_KEY"))


# 🔹 Basic chat response (already good)
def get_ai_response(user_message):
    response = client.chat.completions.create(
        model="llama-3.1-8b-instant",
        messages=[
            {
                "role": "system",
                "content": "You are a smart AI shopping assistant. Give short, clear, helpful answers."
            },
            {"role": "user", "content": user_message}
        ]
    )

    return response.choices[0].message.content


# 🔥 MAIN FUNCTION (IMPORTANT)
def ai_select_best(products, user_query):
    """
    AI selects best product based on:
    - price
    - rating
    - features
    - user intent
    """

    try:
        # 🧠 Convert products into short structured format
        product_data = []

        for i, p in enumerate(products):
            product_data.append({
                "id": i,
                "title": p.get("title"),
                "price": p.get("price"),
                "rating": p.get("rating"),
                "source": p.get("source")
            })

        # 🔥 PROMPT
        prompt = f"""
You are an expert AI shopping assistant.

User Query:
{user_query}

Products:
{json.dumps(product_data, indent=2)}

Task:
1. Select the BEST product based on value for money, rating, and relevance to user query.
2. Give short reason.
3. Return JSON only (no extra text)

Format:
{{
  "best_product_id": number,
  "reason": "short explanation"
}}
"""

        # 🤖 Call LLM
        response = client.chat.completions.create(
            model="llama-3.1-8b-instant",
            messages=[
                {"role": "system", "content": "You only return valid JSON."},
                {"role": "user", "content": prompt}
            ],
            temperature=0.3
        )

        ai_output = response.choices[0].message.content

        # 🧠 Parse JSON safely
        parsed = json.loads(ai_output)

        best_id = parsed.get("best_product_id", 0)
        reason = parsed.get("reason", "Best value product")

        best_product = products[best_id]
        best_product["ai_reason"] = reason

        return best_product

    except Exception as e:
        print("AI ERROR:", e)

        # fallback (important)
        best = sorted(products, key=lambda x: x.get("rating", 0), reverse=True)[0]
        best["ai_reason"] = "Selected based on highest rating"

        return best


# 🔥 BONUS: Rank all products (AI scoring)
def ai_rank_products(products, user_query):
    try:
        product_data = []

        for i, p in enumerate(products):
            product_data.append({
                "id": i,
                "title": p.get("title"),
                "price": p.get("price"),
                "rating": p.get("rating")
            })

        prompt = f"""
User Query: {user_query}

Products:
{json.dumps(product_data)}

Task:
Give score (0-100) to each product based on best choice.

Return JSON:
[
  {{ "id": 0, "score": 85 }},
  {{ "id": 1, "score": 70 }}
]
"""

        response = client.chat.completions.create(
            model="llama-3.1-8b-instant",
            messages=[
                {"role": "system", "content": "Return only JSON."},
                {"role": "user", "content": prompt}
            ],
            temperature=0.3
        )

        scores = json.loads(response.choices[0].message.content)

        for item in scores:
            products[item["id"]]["score"] = item["score"]

        return sorted(products, key=lambda x: x.get("score", 0), reverse=True)

    except Exception as e:
        print("Ranking Error:", e)
        return products