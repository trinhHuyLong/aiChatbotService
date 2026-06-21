import os
from motor.motor_asyncio import AsyncIOMotorClient
from dotenv import load_dotenv

load_dotenv()

MONGO_URI = os.getenv("MONGO_URI", "mongodb://localhost:27017")

# Kết nối tới MongoDB
client = AsyncIOMotorClient(MONGO_URI)

# Tạo một Database riêng cho Chatbot (ví dụ: chatbot_db)
db = client.chatbot_db

# Collection để lưu tin nhắn
chat_history_collection = db.get_collection("chat_history")