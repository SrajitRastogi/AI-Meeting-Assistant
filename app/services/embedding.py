# import numpy as np
# from sentence_transformers import SentenceTransformer
# import chromadb
# from chromadb.config import Settings
# import uuid
# from typing import List, Dict, Any, Tuple
# from sklearn.metrics.pairwise import cosine_similarity

# class EmbeddingManager:
#     def __init__(self, model_name: str = 'all-MiniLM-L6-v2'):
#         self.model_name = model_name
#         self.model = None
#         self._load_model()

    
#     def _load_model(self):
#         try:
#             print(f"Loading Embedding Model : {self.model_name}")
#             self.model = SentenceTransformer(self.model_name)
#             print(f"Model loaded successfully. Embedding dimensions : {self.model.get_sentence_embedding_dimension()}")
#         except Exception as e:
#             print(f"Error loading model {self.model_name}:{e}")
#             raise

    
#     def _generate_embeddings(self, texts:Any) :
#         if not self.model:
#             raise ValueError("Model not loaded")
        
#         print(f"Generating embeddings for {len(texts)} texts...")
#         embeddings = self.model.encode(texts, show_progress_bar=True, convert_to_numpy=True)
#         print(f"Generated embeddings with shape : {embeddings.shape}")
#         return embeddings
    
#     def embed_documents(self, texts) :
#         embeddings =  self._generate_embeddings(texts)
#         embeddings = embeddings / np.linalg.norm(embeddings, axis=1, keepdims=True)
#         return embeddings.astype(float)
    
#     def embed_query(self, query) -> np.ndarray:
#         embeddings =  self._generate_embeddings([query])[0]
#         embeddings = embeddings / np.linalg.norm(embeddings)
#         return embeddings.astype(float)



# embeddingManager = EmbeddingManager()

from sentence_transformers import SentenceTransformer
import numpy as np

class EmbeddingManager:
    def __init__(self):
        self.model = SentenceTransformer("all-MiniLM-L6-v2")
        print("Embedding model loaded")

    def embed_documents(self, texts):
        embeddings = self.model.encode(texts, convert_to_numpy=True)
        embeddings = embeddings / np.linalg.norm(embeddings, axis=1, keepdims=True)  # 🔥 normalize
        return embeddings.astype(float)

    def embed_query(self, query):
        embedding = self.model.encode([query], convert_to_numpy=True)[0]
        embedding = embedding / np.linalg.norm(embedding)
        return embedding.astype(float)

# SINGLE INSTANCE (VERY IMPORTANT)
embeddingManager = EmbeddingManager()