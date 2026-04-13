import os
from fastapi import FastAPI
from pydantic import BaseModel
from typing import List
import chromadb
from chromadb.utils import embedding_functions
from openai import OpenAI

# ------------------------
# INIT
# ------------------------
app = FastAPI()

client = OpenAI(api_key="YOUR_API_KEY")
# Persistent DB
chroma_client = chromadb.Client()
collection = chroma_client.get_or_create_collection(name="memory")

# ------------------------
# REQUEST
# ------------------------
class QueryInput(BaseModel):
    user_query: str
    user_id: str


# ------------------------
# STORE MEMORY
# ------------------------
def store_memory(user_id, text):
    collection.add(
        documents=[text],
        metadatas=[{"user_id": user_id}],
        ids=[f"{user_id}_{hash(text)}"]
    )


# ------------------------
# RETRIEVE MEMORY
# ------------------------
def retrieve_memory(user_id, query):
    results = collection.query(
        query_texts=[query],
        n_results=3
    )

    docs = results.get("documents", [[]])[0]

    # filter by user_id
    filtered = []
    for doc, meta in zip(docs, results.get("metadatas", [[]])[0]):
        if meta["user_id"] == user_id:
            filtered.append(doc)

    return filtered


# ------------------------
# TOOL: WEB SEARCH (mock)
# ------------------------
def web_search(query):
    return [f"Web result about {query}"]


# ------------------------
# AGENT DECISION
# ------------------------
def decide_tool(query):
    if "latest" in query or "news" in query:
        return "web"
    return "vector"


# ------------------------
# GENERATE ANSWER (LLM)
# ------------------------
def generate_answer(query, context):
    prompt = f"""
    Answer the question based on context.

    Context:
    {context}

    Question:
    {query}
    """

    response = client.chat.completions.create(
        model="gpt-4o-mini",
        messages=[{"role": "user", "content": prompt}]
    )

    return response.choices[0].message.content


# ------------------------
# SELF EVALUATION (LLM)
# ------------------------
def self_evaluate(query, answer):
    prompt = f"""
    Evaluate this answer quality from 0 to 1.

    Question: {query}
    Answer: {answer}

    Only return a number.
    """

    response = client.chat.completions.create(
        model="gpt-4o-mini",
        messages=[{"role": "user", "content": prompt}]
    )

    try:
        return float(response.choices[0].message.content.strip())
    except:
        return 0.5


# ------------------------
# AGENTIC RAG
# ------------------------
def agentic_rag(user_id, query):
    tool = decide_tool(query)

    if tool == "vector":
        context = retrieve_memory(user_id, query)
        strategy = "vector_search"
    else:
        context = web_search(query)
        strategy = "web_search"

    answer = generate_answer(query, context)
    score = self_evaluate(query, answer)

    # retry if low score
    if score < 0.7:
        context = context + web_search(query)
        answer = generate_answer(query, context)
        score = self_evaluate(query, answer)
        strategy += " + retry"

    return {
        "grounded_answer": answer,
        "sources": context,
        "retrieval_strategy_used": strategy,
        "self_eval_score": score,
        "personalization_applied": True
    }


# ------------------------
# API
# ------------------------
@app.post("/ask")
def ask(query: QueryInput):
    result = agentic_rag(query.user_id, query.user_query)

    store_memory(query.user_id, query.user_query)

    return result