# 👟 Adidas US Sales Data Analysis

## 📌 Tổng quan dự án (Project Overview)
Dự án này thực hiện phân tích hiệu quả kinh doanh của thương hiệu thời trang Adidas tại thị trường Mỹ (dữ liệu giả định năm 2020 - 2021). Mục tiêu của dự án là ứng dụng các kỹ năng xử lý dữ liệu để tìm ra các insights (thông tin chuyên sâu) về kênh bán hàng, xu hướng mua sắm theo khu vực và biên lợi nhuận của từng dòng sản phẩm, từ đó đưa ra các đề xuất kinh doanh phù hợp.

## 🛠️ Công cụ sử dụng (Tech Stack)
*   **Microsoft Excel:** Tiền xử lý dữ liệu (Data Preprocessing), làm sạch và chuẩn hóa định dạng (Dates, Currency).
*   **SQL Server (T-SQL):** Truy xuất, khám phá dữ liệu (EDA), gom nhóm và tính toán các chỉ số kinh doanh.
*   **Power BI:** Xây dựng mô hình dữ liệu (Data Modeling) và thiết kế Dashboard trực quan có tính tương tác cao.

## 📂 Tập dữ liệu (Dataset)
*   **Nguồn:** [Kaggle / Adidas Sales Dataset] *(Bạn có thể chèn link Kaggle gốc vào đây nếu có)*
*   **Quy mô:** Hơn 9.600 dòng dữ liệu hóa đơn bán lẻ.
*   **Các trường dữ liệu chính:** `Retailer` (Nhà bán lẻ), `Invoice Date` (Ngày bán), `Region/City` (Khu vực), `Product` (Dòng sản phẩm), `Total Sales` (Tổng doanh thu), `Operating Margin` (Biên lợi nhuận hoạt động), `Sales Method` (Kênh bán: In-store, Online, Outlet).

## 🚀 Quy trình thực hiện (Workflow)

### Bước 1: Làm sạch dữ liệu (Data Cleaning)
*   Loại bỏ các dòng tiêu đề thừa (metadata) từ file report gốc để chuyển đổi thành cấu trúc dạng bảng chuẩn (Tabular format).
*   Xử lý các ký tự đặc biệt trong cột tài chính (`$`, `,`, `%`) và chuẩn hóa kiểu dữ liệu trước khi nạp vào cơ sở dữ liệu.
*   Lưu trữ dữ liệu trung gian dưới định dạng `.csv`.

### Bước 2: Truy xuất & Phân tích (Data Analysis with SQL)
Toàn bộ mã nguồn SQL phân tích được lưu trong file `queries.sql`. Các bài toán chính đã giải quyết:
1.  **Phân tích Kênh bán hàng:** Đánh giá phần trăm đóng góp doanh thu của các kênh (In-store vs Online).
2.  **Phân tích Sản phẩm:** Xếp hạng các dòng sản phẩm mang lại biên lợi nhuận cao nhất.
3.  **Phân tích Xu hướng:** Đánh giá hiệu suất bán hàng theo thời gian và khu vực địa lý.

### Bước 3: Trực quan hóa (Data Visualization with Power BI)
Xây dựng Interactive Dashboard cho phép người dùng lọc dữ liệu theo Nhà bán lẻ (Retailer) và Khu vực (Region).
*   **KPI Cards:** Theo dõi nhanh Tổng doanh thu (Total Sales) và Lợi nhuận (Operating Profit).
*   **Biểu đồ phân bổ:** Thể hiện cơ cấu doanh thu theo từng kênh bán hàng.
*   **Phân tích xu hướng:** Trực quan hóa biến động doanh thu theo dòng thời gian.

## 📊 Kết quả Dashboard

![Adidas Sales Dashboard](https://github.com/hoanghung16/Adidas-Sales-Data-Analysis/blob/main/Data-Adidas.png)

## ✍️ Tác giả (Author)
**Nguyễn Hoàng Hưng**
*   Sinh viên năm 4 chuyên ngành Công nghệ Thông tin - Đại học Công nghệ Sài Gòn (STU)
*   Định hướng: Data Analyst Intern / Fresher
*   Email: [hoanghung1644@gmail.com]
