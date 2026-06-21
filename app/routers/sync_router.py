from fastapi import APIRouter, Depends, HTTPException
from app.dependencies.auth import verify_token
from app.services.product_client import fetch_all_products
from app.services.vector_db import sync_data_to_vector_db

router = APIRouter()

@router.post("/sync-data")
async def sync_data(current_user: dict = Depends(verify_token)):
    # Phân quyền: Chỉ cho Admin nạp dữ liệu
    if current_user.get("role") != "admin":
        raise HTTPException(status_code=403, detail="Chỉ Admin mới có quyền thực hiện chức năng này!")

    # Lấy data từ Node.js
    products = await fetch_all_products()
    if not products:
        return {"status": "error", "message": "Không có sản phẩm để đồng bộ hoặc lỗi gọi API."}

    # Nạp vào AI Database
    count = sync_data_to_vector_db(products)
    
    return {"status": "success", "message": f"Đã đồng bộ {count} sản phẩm vào Bộ não AI!"}