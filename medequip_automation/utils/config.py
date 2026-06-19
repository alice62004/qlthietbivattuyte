# -*- coding: utf-8 -*-
"""
Cấu hình trung tâm cho toàn bộ bộ kiểm thử tự động MedEquip.
Chỉnh sửa file này để thay đổi URL, thông tin đăng nhập hoặc thời gian chờ.
"""

# ──────────────────────────────────────────────
#  URL
# ──────────────────────────────────────────────
BASE_URL = "http://localhost:8080"

URLS = {
    "login":     f"{BASE_URL}/login",
    "register":  f"{BASE_URL}/register",
    "dashboard": f"{BASE_URL}/",
    "inventory": f"{BASE_URL}/inventory",
    "imports":   f"{BASE_URL}/imports",
    "exports":   f"{BASE_URL}/exports",
    "returns":   f"{BASE_URL}/returns",
    "users":     f"{BASE_URL}/users",
    "requests":  f"{BASE_URL}/requests",
}

# ──────────────────────────────────────────────
#  Tài khoản kiểm thử
# ──────────────────────────────────────────────
CREDENTIALS = {
    "admin": {
        "email":    "admin@benhvien.vn",
        "password": "123456",
        "role":     "ADMIN",
    },
    "warehouse": {
        "email":    "nvkho@benhvien.vn",
        "password": "123456",
        "role":     "NV_KHO",
    },
    "manager": {
        "email":    "qlkho@benhvien.vn",
        "password": "123456",
        "role":     "QL_KHO",
    },
    "department_head": {
        "email":    "truongkhoa@benhvien.vn",
        "password": "123456",
        "role":     "TRUONG_KHOA",
    },
}

# ──────────────────────────────────────────────
#  Cấu hình WebDriver
# ──────────────────────────────────────────────
BROWSER         = "chrome"
IMPLICIT_WAIT   = 5        # giây
EXPLICIT_WAIT   = 15       # giây
PAGE_LOAD_WAIT  = 20       # giây
HEADLESS        = False    # True = chạy ẩn (không hiện cửa sổ)

# ──────────────────────────────────────────────
#  Thư mục xuất report
# ──────────────────────────────────────────────
REPORT_DIR = "reports"
