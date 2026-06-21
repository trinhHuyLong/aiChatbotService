from pydantic import BaseModel, Field

class ChatRequest(BaseModel):
    message: str = Field(..., min_length=1, description="Câu hỏi từ khách hàng")

class ChatResponse(BaseModel):
    status: str
    reply: str