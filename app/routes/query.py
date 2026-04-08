from fastapi import APIRouter
from app.services.retriever import rag_retreiver
from app.services.llm import LLM

router = APIRouter()

# Initialize LLM once
llm_instance = LLM(llm=None)
llm_instance.initialiseLLM()
llm = llm_instance.getLLM()


@router.get("/query")
def query(q: str, history: str = ""):
    try:
        print("\n--- QUERY START ---")
        print(f"User Query: {q}")

        # 1. Retrieve relevant documents
        retrieved_docs = rag_retreiver._retrieve(q, top_k=5)

        if not retrieved_docs:
            return {
                "question": q,
                "answer": "No relevant information found",
                "sources": 0
            }

        # 2. Build context
        context = "\n\n".join([
            f"[Rank {doc['rank']} | Score: {doc['similarity_score']:.2f}]\n{doc['content']}"
            for doc in retrieved_docs
        ])

        print("\n--- RETRIEVED CONTEXT ---")
        print(context[:500])
        print("--- END CONTEXT ---\n")

        # 3. Prompt
        prompt = f"""
            You are an AI assistant answering questions from a meeting transcript.

            STRICT RULES:
            - Answer ONLY from the context
            - Use chat history for understanding follow-up questions
            - Do NOT hallucinate
            - If answer not found, say "Not mentioned"

            Chat History:
            {history}

            Context:
            {context}

            Current Question:
            {q}

            Answer:
            """

        # 4. LLM call (Groq)
        response = llm.invoke(prompt)

        print(f"LLM Response: {response.content}")
        print("--- QUERY END ---\n")

        return {
            "question": q,
            "answer": response.content,
            "sources": len(retrieved_docs)
        }

    except Exception as e:
        print(f"Error in /query: {e}")
        return {"error": str(e)}