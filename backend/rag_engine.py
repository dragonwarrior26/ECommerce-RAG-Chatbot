import json
import numpy as np
from openai import OpenAI
from typing import List, Dict, Any
import os
import chromadb

# Initialize OpenAI Client
# In a real production app, use os.environ.get("OPENAI_API_KEY")
API_KEY = os.environ.get("OPENAI_API_KEY")
client = OpenAI(api_key=API_KEY)

class RAGEngine:
    def __init__(self, data_path: str = "backend/data/products.json"):
        self.data_path = data_path
        self.products = self._load_products()
        
        # Initialize ChromaDB
        self.chroma_client = chromadb.Client()
        self.collection = self.chroma_client.get_or_create_collection(name="products")
        
        # Populate Vector DB if empty
        if self.collection.count() == 0:
            print("Initializing Vector Database... This may take a while for 10k products.")
            self._index_products()
        else:
            print(f"Vector Database loaded with {self.collection.count()} products.")

    def _load_products(self) -> List[Dict[str, Any]]:
        if not os.path.exists(self.data_path):
            return []
        with open(self.data_path, 'r') as f:
            return json.load(f)

    def _get_embeddings_batch(self, texts: List[str]) -> List[List[float]]:
        try:
            # Replace newlines
            texts = [t.replace("\n", " ") for t in texts]
            response = client.embeddings.create(input=texts, model="text-embedding-3-small")
            return [data.embedding for data in response.data]
        except Exception as e:
            print(f"OpenAI Embedding Error: {e}. Using mock embeddings.")
            # Fallback: Random embeddings
            return [np.random.rand(1536).tolist() for _ in texts]

    def _index_products(self):
        batch_size = 100
        total_products = len(self.products)
        
        for i in range(0, total_products, batch_size):
            batch = self.products[i:i+batch_size]
            ids = [p['id'] for p in batch]
            documents = [f"{p['name']} {p['description']} {p['category']}" for p in batch]
            metadatas = [{"price": p['price'], "category": p['category'], "rating": p.get('rating', 0)} for p in batch]
            
            print(f"Embedding batch {i}/{total_products}...")
            embeddings = self._get_embeddings_batch(documents)
            
            self.collection.add(
                ids=ids,
                embeddings=embeddings,
                metadatas=metadatas,
                documents=documents
            )
        print("Vector Database Indexing Complete.")

    def search(self, query: str, top_k: int = 3) -> List[Dict[str, Any]]:
        try:
            # Generate query embedding
            query_embedding = self._get_embeddings_batch([query])[0]
            
            results = self.collection.query(
                query_embeddings=[query_embedding],
                n_results=top_k
            )
            
            # Map results back to full product data
            retrieved_products = []
            if results['ids']:
                for id in results['ids'][0]:
                    # Find product by ID (In production, fetch from DB by ID)
                    product = next((p for p in self.products if p['id'] == id), None)
                    if product:
                        retrieved_products.append(product)
            
            return retrieved_products
            
        except Exception as e:
            print(f"Search Error: {e}. Returning fallback products.")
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
