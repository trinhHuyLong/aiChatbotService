import os
import google.generativeai as genai
from dotenv import load_dotenv

load_dotenv()
genai.configure(api_key=os.getenv("GEMINI_API_KEY"))
ai_model = genai.GenerativeModel(model_name="gemini-1.5-flash")

async def generate_chat_reply(user_message: str, context_text: str) -> str:
    """Ghép câu hỏi và dữ liệu cửa hàng để hỏi Gemini"""
    system_prompt = f"""
    Bạn là trợ lý tư vấn bán hàng. Khách hàng vừa hỏi: "{user_message}".
    
    Hãy dựa VÀO ĐÚNG thông tin kho hàng dưới đây để trả lời. Nếu không có thông tin, hãy báo hết hàng. Tuyệt đối không tự bịa ra sản phẩm.
    
    [THÔNG TIN TỪ KHO HÀNG]
    {context_text}
    
    [YÊU CẦU BẮT BUỘC] 
    Khi nhắc đến bất kỳ sản phẩm nào, bạn PHẢI định dạng tên sản phẩm dưới dạng Markdown Link để khách có thể click vào xem. 
    Cú pháp chuẩn: [Tên Sản Phẩm](/product/ID_Sản_phẩm)
    Ví dụ: "Dạ shop đang có [Áo Thun Nam](/product/12345) rất hợp với bạn ạ."
    """
    
    try:
        response = ai_model.generate_content(system_prompt)
        return response.text
    except Exception as e:
        print(f"Gemini API Error: {e}")
        return "Xin lỗi, hệ thống AI đang bận. Bạn vui lòng thử lại sau vài giây nhé!"