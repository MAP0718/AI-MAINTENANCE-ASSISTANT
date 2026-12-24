from langchain_groq import ChatGroq
from app.config import GROQ_KEY, GROQ_MODEL
from app.rag.ingest import store

llm = ChatGroq(model=GROQ_MODEL, api_key=GROQ_KEY, temperature=0)

PROMPT = """You answer maintenance questions using only the context.
If the context does not contain the answer, reply exactly: Not found in documents."""

def ask(question: str):
    docs = store.similarity_search(question, k=3)                  # 1. search
    context = "\n\n".join(doc.page_content for doc in docs)        # 2. join
    reply = llm.invoke([("system", PROMPT),                        # 3. answer
                        ("human", f"Context:\n{context}\n\nQuestion: {question}")])
    chunks = [{"source": d.metadata["source"], "text": d.page_content} for d in docs]
    print("Retrieved:", chunks)
    return {"answer": reply.content, "chunks": chunks}