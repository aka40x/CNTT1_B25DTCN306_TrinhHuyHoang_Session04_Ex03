""" 
    Input: query parameters keyword (string, optional), max_price (float, optional)
    Output: danh sách sản phẩm (JSON) thỏa điều kiện lọc, hoặc lỗi 400 nếu max_price < 0
    Giải pháp: Dùng FastAPI với Query() để khai báo tham số optional. Duyệt qua danh sách products, áp dụng điều kiện lọc dần (keyword không phân biệt hoa thường, max_price so sánh số).
    Các bước xử lý:

    Nhận request, đọc keyword và max_price
    Validate max_price: nếu có truyền và < 0 → raise HTTPException 400
    Khởi tạo result = products
    Nếu có keyword: lọc các sản phẩm có name.lower() chứa keyword.lower()
    Nếu có max_price: lọc tiếp các sản phẩm có price <= max_price
    Trả về result
"""

from fastapi import FastAPI, Query, HTTPException
from typing import Optional

app = FastAPI(title= "Bài Chuyên Sâu")

products = [
    {"id": 1, "name": "Laptop", "price": 15000000},
    {"id": 2, "name": "Mouse", "price": 200000},
    {"id": 3, "name": "Keyboard", "price": 500000},
    {"id": 4, "name": "Monitor", "price": 3000000}
]

@app.get("/products")
def get_products(keyword: Optional[str] = Query(None), max_price: Optional[float] = Query(None)):
    if max_price is not None and max_price < 0:
        raise HTTPException(status_code=400, detail="max_price không được âm")

    result = products

    if keyword:
        result = [p for p in result if keyword.lower() in p["name"].lower()]

    if max_price is not None:
        result = [p for p in result if p["price"] <= max_price]

    return result