from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

app = FastAPI(title="ECommerce RAG Chatbot")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

from backend.rag_engine import rag_engine
from backend.models import ChatRequest, ChatResponse

@app.get("/health")
async def health_check():
    return {"status": "ok"}

@app.post("/chat", response_model=ChatResponse)
async def chat(request: ChatRequest):
    # 1. Retrieve relevant products
    products = rag_engine.search(request.message)
    
    # 2. Generate response (using mock LLM for now)
    response_text = rag_engine.generate_response(request.message, products)
    
    return ChatResponse(
        response=response_text,
        products=products
    )

@app.get("/products")
async def get_products():
    return rag_engine.products

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)
