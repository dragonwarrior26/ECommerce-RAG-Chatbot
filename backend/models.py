from pydantic import BaseModel
from typing import List, Optional

class ChatRequest(BaseModel):
    message: str

class Product(BaseModel):
    id: str
    name: str
    category: str
    price: float
    description: str
    image: str

class ChatResponse(BaseModel):
    response: str
    products: List[Product]
