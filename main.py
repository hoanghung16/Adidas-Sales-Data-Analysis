import pandas as pd
from fastapi import FastAPI
import google.generativeai as genai
#Cấu Hình AI
genai.configure(api_key="KEY", transport="rest")
model = genai.GenerativeModel('gemini-3.5-flash')
#Cấu hình FastAPI
app = FastAPI(title="Adidas Sales Analytics API")

print('---------------------Loading data---------------------')
df = pd.read_csv('DataAdidas.csv')
print('---------------------Data loaded successfully---------------------')
@app.get("/")
def main():
    return {"message": "Chao"}
@app.get("/api/overview")
def get_overview():
    tong_doanh_thu= df['Total Sales'].sum()
    tong_don_hang = len(df)
    return {
        "message": "Tổng doanh thu và tổng đơn hàng",
        "Data": {
            "Tổng doanh thu": float(tong_doanh_thu),
            "Tổng đơn hàng": int(tong_don_hang)
        }
    }
@app.get("/api/top-products")
def get_top_products():
    top_products = df.groupby('Product')['Total Sales'].sum().sort_values(ascending=False).head(5).reset_index()
    return {
        "message": "Top 5 sản phẩm bán chạy nhất",
        "Data": top_products.to_dict(orient='records')
    }

@app.get("/api/sales")
def filter_sales(method: str = "Online"):
    # Lọc DataFrame theo cột Sales Method
    filtered_df = df[df['Sales Method'] == method]
    
    if filtered_df.empty:
        return {"status": "error", "message": f"Không tìm thấy dữ liệu cho kênh: {method}"}
    
    doanh_thu = filtered_df['Total Sales'].sum()
    
    return {
        "status": "success",
        "filter": method,
        "data": {
            "doanh_thu": float(doanh_thu),
            "so_luong_don_hang": int(len(filtered_df))
        }
    }
# Tạo một biến toàn cục (Global variable) để làm "tủ lưu trữ"
cache_ai_analysis = None

@app.get("/api/ai-insights")
def get_ai_insights():
    global cache_ai_analysis
    
    top_products = df.groupby('Product')['Total Sales'].sum().sort_values(ascending=False).head(3)
    
    # 1. Lấy từ Cache nếu có
    if cache_ai_analysis is not None:
        return {"status": "success", "ai_analysis": cache_ai_analysis, "source": "cache"}
        
    # 2. Gọi AI
    try:
        thong_ke_chuoi = top_products.to_string()
        prompt = f"Phân tích doanh thu: {thong_ke_chuoi}. Hãy cho lời khuyên."
        response = model.generate_content(prompt)
        cache_ai_analysis = response.text.strip()
        return {"status": "success", "ai_analysis": cache_ai_analysis, "source": "ai"}
        
    except Exception as e:
        # 3. DỰ PHÒNG: Trả về câu trả lời giả lập nếu AI lỗi hoặc hết quota
        mock_response = (
            "Dựa trên dữ liệu doanh thu, các sản phẩm chủ lực đang hoạt động tốt. "
            "Chiến lược tháng tới: Tăng cường quảng cáo cho sản phẩm dẫn đầu "
            "và xem xét tối ưu hóa giá cho các sản phẩm còn lại. (Dữ liệu dự phòng)"
        )
        return {
            "status": "success", 
            "ai_analysis": mock_response, 
            "source": "mock_data",
            "error_log": str(e)
        }