import chromadb

# Khởi tạo Vector Database lưu tại thư mục local
chroma_client = chromadb.PersistentClient(path="./vector_storage")
product_collection = chroma_client.get_or_create_collection(name="ecommerce_products")

def sync_data_to_vector_db(products: list):
    """Xóa dữ liệu cũ và nạp danh sách sản phẩm mới vào ChromaDB"""
    # 1. Xóa data cũ
    existing_ids = product_collection.get()["ids"]
    if existing_ids:
        product_collection.delete(ids=existing_ids)

    if not products:
        return 0

    # 2. Chuẩn bị data mới
    documents = []
    metadatas = []
    ids = []

    for prod in products:
        # Giả sử DB Node.js trả về _id, name, description, price
        prod_id = str(prod.get('_id', 'unknown'))
        name = prod.get('name', '')
        desc = prod.get('description', '')
        price = prod.get('price', 0)
        
        doc_text = f"Sản phẩm: {name}. Mô tả: {desc}. Giá: {price} VNĐ."
        
        documents.append(doc_text)
        metadatas.append({"product_id": prod_id, "name": name, "price": price})
        ids.append(prod_id)

    # 3. Lưu vào DB
    product_collection.add(documents=documents, metadatas=metadatas, ids=ids)
    return len(products)

def search_relevant_products(query: str, top_k: int = 3):
    """Tìm kiếm N sản phẩm có ý nghĩa sát với câu hỏi nhất"""
    results = product_collection.query(query_texts=[query], n_results=top_k)
    
    context_text = ""
    # Nếu có kết quả trả về
    if results['metadatas'] and len(results['metadatas']) > 0 and results['metadatas'][0]:
        for meta in results['metadatas'][0]:
            context_text += f"- Tên: {meta['name']} | Giá: {meta['price']} | ID_Sản_phẩm: {meta['product_id']}\n"
    
    return context_text if context_text else "Hiện tại không có sản phẩm nào phù hợp trong kho."