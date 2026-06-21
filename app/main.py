import uvicorn
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

# Import các router
from app.routers import chat_router, sync_router

app = FastAPI(title="Ecommerce AI Chatbot Service")

# Cấu hình CORS để Frontend (React) gọi không bị lỗi
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Gắn các Router vào API
app.include_router(sync_router.router, prefix="/api/v1/chatbot", tags=["Admin Sync"])
app.include_router(chat_router.router, prefix="/api/v1/chatbot", tags=["User Chat"])

@app.get("/health")
def health_check():
    return {"status": "ok", "service": "Chatbot Service"}

if __name__ == "__main__":
    uvicorn.run("main:app", host="0.0.0.0", port=3003, reload=True)