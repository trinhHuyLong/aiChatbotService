from fastapi import APIRouter, Depends
from datetime import datetime
from app.schemas.payload import ChatRequest, ChatResponse
from app.dependencies.auth import verify_token
from app.dependencies.database import chat_history_collection
from app.services.vector_db import search_relevant_products
from app.services.ai_service import generate_chat_reply

router = APIRouter()

@router.post("/chat", response_model=ChatResponse)
async def handle_chat(payload: ChatRequest, current_user: dict = Depends(verify_token)):
    user_id = current_user.get("userId")
    user_msg = payload.message
    timestamp = datetime.utcnow()

    # 1. Tìm thông tin sản phẩm liên quan từ Vector DB
    context = search_relevant_products(user_msg)
    
    # 2. Bơm vào AI và lấy câu trả lời
    bot_reply = await generate_chat_reply(user_msg, context)
    
    # 3. LƯU LỊCH SỬ VÀO MONGODB
    # Dùng hàm $push của MongoDB để thêm tin nhắn vào mảng 'messages' của đúng user đó
    # Nếu user này chưa từng chat (chưa có document), setOnInsert sẽ tạo mới
    await chat_history_collection.update_one(
        {"userId": user_id},
        {
            "$push": {
                "messages": {
                    "$each": [
                        {"role": "user", "text": user_msg, "timestamp": timestamp},
                        {"role": "bot", "text": bot_reply, "timestamp": datetime.utcnow()}
                    ]
                }
            },
            "$setOnInsert": {"userId": user_id}
        },
        upsert=True # Rất quan trọng: Không tìm thấy document thì tạo mới
    )
    
    # 4. Trả kết quả về cho Frontend
    return ChatResponse(status="success", reply=bot_reply)

@router.get("/history")
async def get_chat_history(current_user: dict = Depends(verify_token)):
    user_id = current_user.get("userId")
    
    # Tìm lịch sử của user này trong MongoDB
    history = await chat_history_collection.find_one({"userId": user_id}, {"_id": 0})
    
    if history:
        return {"status": "success", "data": history["messages"]}
    else:
        return {"status": "success", "data": []} # Chưa chat bao giờ