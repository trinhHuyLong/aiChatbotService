import os
import httpx
from dotenv import load_dotenv

load_dotenv()
PRODUCT_SERVICE_URL = os.getenv("PRODUCT_SERVICE_URL", "http://localhost:3002")

async def fetch_all_products():
    """Gọi sang Node.js để lấy danh sách sản phẩm"""
    async with httpx.AsyncClient() as client:
        try:
            # Chú ý: Đường dẫn này phụ thuộc vào API thực tế bên Node.js của bạn
            response = await client.get(f"{PRODUCT_SERVICE_URL}/api/v1/products", timeout=10.0)
            if response.status_code == 200:
                data = response.json()
                return data.get("data", [])
            return []
        except Exception as e:
            print(f"Lỗi kết nối Product Service: {e}")
            return []