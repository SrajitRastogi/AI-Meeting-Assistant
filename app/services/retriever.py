from typing import List, Dict, Any
from app.db.vector_store import VectorStore  # Import VectorStore from its module
from app.services.embedding import EmbeddingManager
from app.db.vector_store import vector_store
from app.services.embedding import embeddingManager

class RAGRetriever:
    def __init__(self, vector_store: VectorStore, embedding_manager:EmbeddingManager):
        self.vector_store = vector_store
        self.embedding_manager = embedding_manager

    def _retrieve(self, query:str, top_k : int = 10,score_threshold: float = 0.0) -> List[Dict[str,Any]]:
        print(f"Total documents in DB: {self.vector_store.collection.count()}")
        print(f"Retrieving result for query : {query}")
        print(f"Tok K : {top_k}, Threshold : {score_threshold}")

        query = f"{query}. Include names, responsibilities, tasks, and assigned work."
        query_embedding = self.embedding_manager.embed_query(query)

        try:
            # results = self.vector_store.collection.query(
            #     query_embeddings=[query_embedding.tolist()],
            #     n_results=top_k
            # )
            results = self.vector_store.collection.query(
                query_embeddings=[query_embedding.tolist()],
                n_results=top_k,
                include=["documents", "metadatas", "distances"]
            )
            print("\n--- RAW RESULTS ---")
            print(results)
            print("--- END RAW ---\n")
            # results = self.vector_store.collection.query(
            #     query_texts=[query],
            #     n_results=top_k,
            #     include=["documents", "metadatas", "distances"]
            # )

            retrieved_docs = []
            if results['documents'] and results['documents'][0]:
                documents = results['documents'][0]
                metadatas = results['metadatas'][0]
                distances = results['distances'][0]
                ids = results['ids'][0]
                print("Distances:", distances)

            

                for i, (doc_id, document, metadata, distance) in enumerate(zip(ids, documents, metadatas, distances)):
                    similarity_score = 1 / (1 + distance)

                    if similarity_score > score_threshold:
                        retrieved_docs.append(
                            {
                                'id':doc_id,
                                'content':document,
                                'metadata':metadata,
                                'similarity_score':similarity_score,
                                'distance':distance,
                                'rank':i + 1
                            }
                        )
                
                print(f"Retrieved document : {retrieved_docs}")
            else:
                print(f"No document found")
            
            return retrieved_docs
        
        except Exception as e:
            print(f"Error with Exception : {e}")
            

rag_retreiver = RAGRetriever(vector_store=vector_store,embedding_manager=embeddingManager)