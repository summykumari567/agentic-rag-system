# 🚀 Agentic RAG System with Memory & Self-Evaluation

## 📌 Overview

This project implements a **production-style Agentic Retrieval-Augmented Generation (RAG) system** with:

* Long-term memory (persistent vector database)
* Adaptive retrieval (vector search + web search)
* Self-evaluation and retry mechanism
* Personalized responses using user history

The system simulates how modern AI assistants (like ChatGPT) **remember, reason, and improve responses automatically**.

---

## ✨ Features

### 🧠 1. Persistent Memory

* Stores past conversations using **ChromaDB**
* Retrieves relevant history based on user query
* Supports **user-specific personalization**

---

### 🤖 2. Agentic Decision Making

* Automatically chooses:

  * **Vector Search** → for past knowledge
  * **Web Search (mock)** → for latest info

---

### 🔍 3. Retrieval-Augmented Generation (RAG)

* Retrieves relevant context
* Generates answer using LLM (OpenAI)

---

### 📊 4. Self-Evaluation

* Uses LLM to score answer quality (0 → 1)
* If score < 0.7 → system retries with better context

---

### 🔁 5. Retry Mechanism

* Improves answer automatically
* Expands context with additional sources

---

### 👤 6. Personalization

* Uses `user_id` to maintain separate memory
* Responses are tailored to individual users

---

## 🏗️ Architecture

User Query → Agent Decision → Retrieval (Vector/Web) → LLM Generation → Self-Evaluation → Retry (if needed) → Final Response → Store Memory

---

## 🛠️ Tech Stack

* **Backend:** FastAPI
* **LLM:** OpenAI (GPT-4o-mini)
* **Vector DB:** ChromaDB
* **Language:** Python

---

## 📂 Project Structure

```
agentic-rag-system/
│── main.py
│── requirements.txt
│── README.md
│── .gitignore
```

---

## ⚙️ Installation

### 1. Clone Repository

```bash
git clone https://github.com/YOUR_USERNAME/agentic-rag-system.git
cd agentic-rag-system
```

---

### 2. Install Dependencies

```bash
pip install -r requirements.txt
```

---

### 3. Add OpenAI API Key

Create a `.env` file:

```
OPENAI_API_KEY=your_api_key_here
```

Or directly replace in code:

```python
client = OpenAI(api_key="YOUR_API_KEY")
```

---

### 4. Run Server

```bash
uvicorn main:app --reload
```

---

### 5. Open API Docs

```
http://127.0.0.1:8000/docs
```

---

## 📡 API Usage

### Endpoint

```
POST /ask
```

### Request Body

```json
{
  "user_query": "What is artificial intelligence?",
  "user_id": "user123"
}
```

---

### Response Format

```json
{
  "grounded_answer": "Generated answer...",
  "sources": ["retrieved context"],
  "retrieval_strategy_used": "vector_search",
  "self_eval_score": 0.85,
  "personalization_applied": true
}
```

---

## 🔥 Example Use Case

User asks:

> "What did I ask before about AI?"

System:

* Retrieves past queries
* Generates personalized answer
* Improves response if quality is low

---

## 📈 Key Highlights

* Simulates **real-world AI system behavior**
* Implements **agentic workflow (decision + retry)**
* Demonstrates **memory + reasoning + improvement loop**

---

## ⚠️ Limitations

* Web search is currently mocked
* Basic agent decision logic
* No UI/dashboard (backend only)

---

## 🚀 Future Improvements

* Integrate real web search (SerpAPI)
* Use LangGraph for advanced agent workflows
* Add feedback learning system
* Build monitoring dashboard (Streamlit)
* Deploy on cloud (Render / AWS / Railway)

---

## 🧑‍💻 Author

**Your Name**

GitHub:https://github.com/summykumari567

---

## ⭐ Resume Line

Built a production-style Agentic RAG system with persistent memory, adaptive retrieval, and self-evaluation using FastAPI, OpenAI, and ChromaDB.
