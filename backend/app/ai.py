import os
from groq import Groq
from dotenv import load_dotenv

# ==============================
# LOAD ENV VARIABLES
# ==============================
load_dotenv()

GROQ_API_KEY = os.getenv("GROQ_API_KEY")

if not GROQ_API_KEY:
    raise ValueError("❌ GROQ_API_KEY not found in .env file")

# ==============================
# INIT GROQ CLIENT
# ==============================
client = Groq(api_key=GROQ_API_KEY)

# ==============================
# HELPER: Detect product query
# ==============================
def is_product_query(message: str):
    keywords = ["buy", "price", "under", "best", "phone", "laptop", "headphones"]
    return any(word in message.lower() for word in keywords)

# ==============================
# MAIN AI FUNCTION
# ==============================
def get_ai_response(message: str):
    try:
        if not message.strip():
            return {"type": "text", "data": "⚠️ Please enter a valid message."}

        # ==============================
        # PRODUCT RESPONSE (DEMO)
        # ==============================
        if is_product_query(message):
            return {
                "type": "products",
                "data": [
                    {
                        "name": "iPhone 13",
                        "price": "52000",
                        "rating": "4.6",
                        "image": "https://m.media-amazon.com/images/I/61l9ppRIiqL._SX679_.jpg",
                        "link": "https://www.amazon.in/"
                    },
                    {
                        "name": "Samsung Galaxy S21",
                        "price": "42000",
                        "rating": "4.4",
                        "image": "https://m.media-amazon.com/images/I/71d7rfSl0wL._SX679_.jpg",
                        "link": "https://www.flipkart.com/"
                    }
                ]
            }

        # ==============================
        # NORMAL AI TEXT RESPONSE
        # ==============================
        response = client.chat.completions.create(
            model="llama-3.1-8b-instant",
            messages=[
                {
                    "role": "system",
                    "content": (
                        "You are BuyWise, an intelligent AI shopping assistant. "
                        "Give short, useful answers."
                    )
                },
                {
                    "role": "user",
                    "content": message
                }
            ],
            temperature=0.7,
            max_tokens=300
        )

        reply = response.choices[0].message.content

        return {
            "type": "text",
            "data": reply.strip() if reply else "⚠️ No response"
        }

    except Exception as e:
        print("❌ AI ERROR:", str(e))
        return {
            "type": "text",
            "data": "⚠️ AI service unavailable"
        }