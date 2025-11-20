import json
import numpy as np
from openai import OpenAI
from typing import List, Dict, Any
import os

# Initialize OpenAI Client
# In a real production app, use os.environ.get("OPENAI_API_KEY")
API_KEY = os.environ.get("OPENAI_API_KEY")
client = OpenAI(api_key=API_KEY)

class RAGEngine:
    def __init__(self, data_path: str = "backend/data/products.json"):
        self.data_path = data_path
        self.products = self._load_products()
        self.embeddings = self._embed_products()

    def _load_products(self) -> List[Dict[str, Any]]:
        if not os.path.exists(self.data_path):
            return []
        with open(self.data_path, 'r') as f:
            return json.load(f)

    def _get_embedding(self, text: str) -> List[float]:
        try:
            text = text.replace("\n", " ")
            return client.embeddings.create(input=[text], model="text-embedding-3-small").data[0].embedding
        except Exception as e:
            print(f"OpenAI Embedding Error: {e}. Using mock embedding.")
            # Return a random vector of size 1536 (standard for text-embedding-3-small)
            return np.random.rand(1536).tolist()

    def _embed_products(self) -> np.ndarray:
        embeddings = []
        for p in self.products:
            text = f"{p['name']} {p['description']} {p['category']}"
            embeddings.append(self._get_embedding(text))
        
        return np.array(embeddings)

    def search(self, query: str, top_k: int = 3) -> List[Dict[str, Any]]:
        if len(self.products) == 0:
            return []
        
        query_embedding = self._get_embedding(query)
        
        # Calculate cosine similarity
        try:
            similarities = np.dot(self.embeddings, query_embedding) / (
                np.linalg.norm(self.embeddings, axis=1) * np.linalg.norm(query_embedding)
            )
            # Get top k indices
            top_indices = np.argsort(similarities)[-top_k:][::-1]
            
            results = []
            for idx in top_indices:
                results.append(self.products[idx])
            return results
        except Exception as e:
            print(f"Search Error: {e}. Returning all products.")
            return self.products[:top_k]

    def generate_response(self, query: str, retrieved_products: List[Dict[str, Any]]) -> str:
        context = "\n".join([f"- {p['name']} (${p['price']}): {p['description']}" for p in retrieved_products])
        
        system_prompt = """You are an expert E-Commerce Sales Assistant. 
        Your goal is to help users find the best products based on their needs.
        Use the provided context to answer the user's question.
        Be enthusiastic, professional, and concise.
        If the user asks about something not in the context, politely say you only have information on the listed products.
        """
        
        user_prompt = f"""Context:
        {context}
        
        User Question: {query}
        """
        
        try:
            response = client.chat.completions.create(
                model="gpt-4o",
                messages=[
                    {"role": "system", "content": system_prompt},
                    {"role": "user", "content": user_prompt}
                ]
            )
            return response.choices[0].message.content
        except Exception as e:
            print(f"Generation Error: {e}. Using fallback response.")
            product_names = ", ".join([p['name'] for p in retrieved_products])
            return f"I'm currently running in offline mode (OpenAI unavailable), but here are some products I found for you: {product_names}."

# Singleton instance
rag_engine = RAGEngine()
