from fastapi import APIRouter
from app.utils.chunking import chunk_text
from app.services.embedding import embeddingManager
from app.db.vector_store import vector_store
from langchain_core.documents import Document

router = APIRouter()

@router.post("/upload")
def upload_transcript(text: str):
    try:
        # 1. Chunk
        raw_chunks = chunk_text(text)

        # 2. Convert to Documents
        docs = []
        for i, chunk in enumerate(raw_chunks):
            docs.append(
                Document(
                    page_content=chunk,
                    metadata={
                        "chunk_id": i,
                        "source": "meeting"
                    }
                )
            )

        # 3. Extract text for embedding
        texts = [doc.page_content for doc in docs]

        # 4. Generate embeddings
        embeddings = embeddingManager.embed_documents(texts)

        # 5. Store in Chroma
        # vector_store.add_documents(docs, embeddings)
        vector_store.collection.add(
            documents=[doc.page_content for doc in docs],
            metadatas=[doc.metadata for doc in docs],
            embeddings=[emb.tolist() for emb in embeddings],
            ids=[f"id_{i}" for i in range(len(docs))]
        )

        return {
            "message": "Upload successful",
            "chunks": len(docs)
        }

    except Exception as e:
        return {"error": str(e)}