from fastapi import FastAPI
from pydantic import BaseModel, Field, EmailStr, field_validator
from typing import Optional
import random

# Khởi tạo ứng dụng FastAPI
app = FastAPI(title="Student Registration API")

# Định nghĩa Request Body với Pydantic BaseModel
class StudentRegistration(BaseModel):
    full_name: str = Field(..., min_length=3, description="Họ và tên, không để trống, tối thiểu 3 ký tự")
    email: EmailStr = Field(..., description="Bắt buộc, phải đúng định dạng email")
    age: int = Field(..., ge=15, le=60, description="Tuổi từ 15 đến 60")
    # Sử dụng Regex (pattern) để ép buộc phone chỉ chứa số và có độ dài 10-11 ký tự
    phone: str = Field(..., pattern=r"^\d{10,11}$", description="Số điện thoại, chỉ chứa số, 10-11 ký tự")
    course: str = Field(..., description="Tên khóa học")
    note: Optional[str] = Field(default=None, max_length=200, description="Ghi chú tối đa 200 ký tự")

    # --- GỢI Ý SÁNG TẠO 1: CHUẨN HÓA DỮ LIỆU ---
    
    @field_validator('full_name')
    @classmethod
    def normalize_full_name(cls, value: str) -> str:
        # Xóa khoảng trắng thừa 2 đầu và Viết Hoa Chữ Cái Đầu
        return value.strip().title()

    @field_validator('email')
    @classmethod
    def normalize_email(cls, value: str) -> str:
        # Xóa khoảng trắng thừa và chuyển email về chữ thường
        return value.strip().lower()


# API Endpoint Đăng ký học viên
@app.post("/students/register")
async def register_student(student: StudentRegistration):
    # --- GỢI Ý SÁNG TẠO 2: TẠO MÃ HỌC VIÊN TỰ ĐỘNG ---
    # Sinh mã học viên ngẫu nhiên (VD: HV83925)
    student_code = f"HV{random.randint(10000, 99999)}"

    # Trả về kết quả nếu toàn bộ dữ liệu đã pass qua bộ validate của Pydantic
    return {
        "message": "Đăng ký học viên thành công",
        "data": {
            "student_code": student_code,
            "full_name": student.full_name,
            "email": student.email,
            "age": student.age,
            "phone": student.phone,
            "course": student.course,
            "note": student.note
        }
    }