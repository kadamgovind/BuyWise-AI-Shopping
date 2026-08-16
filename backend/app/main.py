from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
import os
from groq import Groq

#from backend.ai import get_ai_response
from dotenv import load_dotenv
load_dotenv()
# ==============================
# APP INIT
# ==============================
app = FastAPI()

# ==============================
# CORS (VERY IMPORTANT)
# ==============================
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # production me restrict karna
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# ==============================
# GROQ SETUP
# ==============================
GROQ_API_KEY = os.getenv("GROQ_API_KEY")

if not GROQ_API_KEY:
    raise Exception("❌ GROQ_API_KEY not found in environment variables")

client = Groq(api_key=GROQ_API_KEY)

# ==============================
# REQUEST MODEL
# ==============================
class ChatRequest(BaseModel):
    message: str

# ==============================
# HEALTH CHECK
# ==============================
@app.get("/")
def root():
    return {"status": "AIRA Backend Running 🚀"}

# ==============================
# CHAT API
# ==============================
@app.post("/chat")
def chat(req: ChatRequest):
    try:
        if not req.message.strip():
            raise HTTPException(status_code=400, detail="Message cannot be empty")

        response = client.chat.completions.create(
            model="llama-3.1-8b-instant",
            messages=[
                {
                    "role": "system",
                    "content": "You are AIRA, a smart AI shopping assistant. Help users find best products, compare them, and give short useful answers."
                },
                {
                    "role": "user",
                    "content": req.message
                }
            ]
        )

        reply = response.choices[0].message.content

        return {
            "reply": reply
        }

    except Exception as e:
        print("❌ ERROR:", str(e))
        raise HTTPException(status_code=500, detail="AI server error")

# ==============================
# OPTIONAL: FUTURE FEATURE
# ==============================
@app.get("/products")
def get_products():
    return {
        "message": "Product API coming soon 🚀"
    }