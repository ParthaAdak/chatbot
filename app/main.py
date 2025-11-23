from fastapi import FastAPI, Request
from fastapi.middleware.cors import CORSMiddleware
from app.services.retriever import retrieve_relevant_code
import google.generativeai as genai
import os
from dotenv import load_dotenv
import re


app = FastAPI()
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # or replace * with your frontend URL
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)
load_dotenv()

genai.configure(api_key=os.getenv("GOOGLE_API_KEY"))

@app.post("/api/chat/ask")
async def ask_chat(request: Request):
    data = await request.json()
    query = data.get("message", "")

    # Step 1: retrieve relevant code snippets
    context_snippets = retrieve_relevant_code(query)
    context = "\n\n".join(context_snippets)

    # Step 2: combine user question with code context
    prompt = f"""
You are a helpful and concise code assistant.
Use the following project code context to answer the user's question.

Format your response as:
- Clear bullet points
- Each point should explain one concept or file
- Include function names or file paths when relevant
- Keep it short and easy to read

---PROJECT CONTEXT---
{context}

---USER QUESTION---t
{query}
    """

    # Step 3: Get Gemini response
    response = genai.GenerativeModel("gemini-2.5-flash").generate_content(prompt)
    reply = response.text or ""

    # 🧹 Step 4: Clean the response formatting
    # clean_reply = re.sub(r"\*+", "", reply)           # remove asterisks
    # clean_reply = re.sub(r"\n+", " ", clean_reply)    # replace newlines with space
    # clean_reply = re.sub(r"\s{2,}", " ", clean_reply) # remove extra spaces
    # clean_reply = clean_reply.strip()

    # return {"reply": clean_reply}
    return {"reply": reply.strip()}

