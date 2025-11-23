import os
from dotenv import load_dotenv
import google.generativeai as genai

load_dotenv()
GEN_KEY = os.getenv("GOOGLE_API_KEY")

genai.configure(api_key=GEN_KEY)
model = genai.GenerativeModel("gemini-2.5-flash")

async def ask_llm(prompt: str) -> str:
    try:
        response = model.generate_content(prompt)
        return response.text if response.text else "⚠️ Could not generate a reply."
    except Exception as e:
        print("LLM error:", e)
        return "⚠️ LLM failed. Check backend logs."
