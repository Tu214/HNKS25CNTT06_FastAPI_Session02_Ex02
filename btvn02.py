from fastapi import FastAPI

app = FastAPI()

students = [
    {"id": 1, "name": "An"},
    {"id": 2, "name": "Binh"},
    {"id": 3, "name": "Cuong"},
]

"""
PHẦN 1: PHÂN TÍCH LỖI
1. Endpoint hiện tại trong source code: GET /student
2. Nguyên nhân lỗi 404 Not Found khi gọi GET /students: Do hệ thống mới chỉ định 
   tuyến đường (route) là "/student", chưa khai báo đường dẫn "/students".
3. Tên endpoint /student chưa phù hợp vì: Lấy một danh sách (nhiều đối tượng) 
   thì tên đường dẫn nên dùng danh từ số nhiều (/students) theo chuẩn RESTful API.
4. Dòng 'return students[0]' chưa đúng vì: Chỉ trả về phần tử đầu tiên trong mảng 
   (sinh viên đầu tiên) thay vì toàn bộ danh sách sinh viên.
5. Đường dẫn đúng theo yêu cầu của khách hàng: GET /students
"""

# PHẦN 2: SỬA LỖI 
@app.get("/students")
def get_all_students():
    return students