from app.services.vector_store import load_vector_store
from groq import Groq
from app.config import GROQ_API_KEY

client = Groq(api_key=GROQ_API_KEY)


def ask_pdf(query: str) -> str:
    # 1. Load vector DB
    vector_store = load_vector_store("data/vector_db")

    # 2. Retrieve relevant chunks
    docs = vector_store.similarity_search(query, k=3)

    # 3. Build context
    context = "\n".join([doc.page_content for doc in docs])

    # 4. Prompt
    prompt = f"""
You are an AI assistant specialized in AI careers.

Use ONLY the context below to answer the question.

Instructions:
- Give a detailed and structured answer
- If the question asks for explanation → explain clearly
- If roadmap → list steps
- Do NOT be vague
- Always mention source = PDF

Context:
{context}

Question:
{query}

Answer:
"""

    # 5. Call Groq
    response = client.chat.completions.create(
        model="llama-3.1-8b-instant",
        messages=[{"role": "user", "content": prompt}],
    )

    return response.choices[0].message.content