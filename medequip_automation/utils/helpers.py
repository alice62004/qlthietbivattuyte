# -*- coding: utf-8 -*-
"""
Các hàm tiện ích dùng chung cho toàn bộ bộ test.
"""
import random
import string
import time
from datetime import datetime


def random_suffix(length: int = 6) -> str:
    """Tạo chuỗi ngẫu nhiên gồm chữ và số."""
    return ''.join(random.choices(string.ascii_lowercase + string.digits, k=length))


def random_email(prefix: str = "test") -> str:
    """Tạo địa chỉ email ngẫu nhiên để tránh trùng lặp giữa các lần chạy test."""
    return f"{prefix}_{random_suffix(8)}@benhvien.vn"


def random_phone() -> str:
    """Tạo số điện thoại Việt Nam hợp lệ ngẫu nhiên (10 chữ số, bắt đầu bằng 03/07/08/09)."""
    prefixes = ["032", "033", "034", "035", "036", "037", "038", "039",
                "070", "079", "077", "076", "078",
                "083", "084", "085", "081", "082",
                "056", "058",
                "092", "098", "091", "094",
                "088", "090", "093"]
    return random.choice(prefixes) + ''.join(random.choices(string.digits, k=7))


def timestamp_str() -> str:
    """Chuỗi timestamp dùng cho việc tạo tên file báo cáo."""
    return datetime.now().strftime("%Y%m%d_%H%M%S")


def slow_type(element, text: str, delay: float = 0.05) -> None:
    """Nhập văn bản chậm, mô phỏng người dùng thực."""
    element.clear()
    for char in text:
        element.send_keys(char)
        time.sleep(delay)


def format_currency_vn(amount: int) -> str:
    """Định dạng số thành kiểu tiền tệ Việt Nam."""
    return f"{amount:,}".replace(",", ".") + " đ"
