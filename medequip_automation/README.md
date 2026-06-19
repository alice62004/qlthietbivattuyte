# MedEquip UI Automation – Selenium + pytest (POM)

Bộ kiểm thử tự động UI cho hệ thống quản lý thiết bị y tế **MedEquip**,  
được xây dựng theo chuẩn **Page Object Model (POM)** với **Python + Selenium + pytest**.

---

## 📂 Cấu trúc thư mục

```
medequip_automation/
│
├── pages/                      # Page Object Classes (POM)
│   ├── base_page.py            # Lớp cha – chứa helper dùng chung
│   ├── login_page.py           # Flow 1: Đăng nhập
│   ├── register_page.py        # Flow 2: Đăng ký
│   ├── dashboard_page.py       # Dashboard + Sidebar navigation
│   ├── inventory_page.py       # Flow 3: Tồn kho
│   ├── imports_page.py         # Flow 4: Nhập kho
│   └── returns_page.py         # Flow 5: Trả thiết bị
│
├── tests/                      # Test Scripts
│   ├── conftest.py             # Fixtures, WebDriver setup, markers
│   ├── test_01_login.py        # 12 test cases – Đăng nhập
│   ├── test_02_register.py     # 12 test cases – Đăng ký
│   ├── test_03_inventory.py    # 10 test cases – Tồn kho
│   ├── test_04_imports.py      # 12 test cases – Nhập kho
│   └── test_05_returns.py      # 13 test cases – Trả thiết bị
│
├── utils/
│   ├── config.py               # Cấu hình URL, credentials, timeouts
│   └── helpers.py              # Hàm tiện ích (random data, slow_type...)
│
├── reports/                    # HTML Reports (tự tạo khi chạy test)
├── requirements.txt            # Thư viện Python cần thiết
├── pytest.ini                  # Cấu hình pytest + HTML report
└── run_tests.bat               # Script chạy nhanh (Windows)
```

---

## 🔄 5 Flow được kiểm thử

| # | Flow | File Test | Số TC | Mô tả |
|---|------|-----------|-------|-------|
| 1 | **Đăng nhập** | `test_01_login.py` | 12 | Happy path, sai thông tin, form trống, đăng xuất |
| 2 | **Đăng ký** | `test_02_register.py` | 12 | 3 vai trò, validation họ tên / email / mật khẩu |
| 3 | **Tồn kho** | `test_03_inventory.py` | 10 | Load trang, tìm kiếm, dialog chi tiết, phân quyền |
| 4 | **Nhập kho** | `test_04_imports.py` | 12 | Tạo phiếu, tìm kiếm, expand, duyệt/từ chối |
| 5 | **Trả thiết bị** | `test_05_returns.py` | 13 | Tabs, khai báo trả, xác nhận, QR, tìm kiếm |
| | **Tổng cộng** | | **59 test cases** | |

---

## ⚙️ Cài đặt môi trường

### Yêu cầu hệ thống
- Python ≥ 3.10
- Google Chrome (phiên bản mới nhất)
- MedEquip Server đang chạy tại `http://localhost:8080`

### Bước 1 – Cài đặt thư viện
```bash
cd medequip_automation
pip install -r requirements.txt
```

> `webdriver-manager` sẽ tự động tải ChromeDriver phù hợp với phiên bản Chrome của máy.

### Bước 2 – Cấu hình tài khoản test
Chỉnh sửa `utils/config.py` để cập nhật email/mật khẩu cho từng vai trò:

```python
CREDENTIALS = {
    "admin":    {"email": "admin@benhvien.vn",     "password": "123456"},
    "warehouse":{"email": "nvkho@benhvien.vn",     "password": "123456"},
    "manager":  {"email": "qlkho@benhvien.vn",     "password": "123456"},
    "department_head": {"email": "truongkhoa@benhvien.vn", "password": "123456"},
}
```

---

## 🚀 Cách chạy kiểm thử

### Cách 1 – Double-click `run_tests.bat`
```
Chạy TẤT CẢ 5 flow → double-click run_tests.bat
Chạy riêng 1 flow   → run_tests.bat login
                      run_tests.bat register
                      run_tests.bat inventory
                      run_tests.bat imports
                      run_tests.bat returns
                      run_tests.bat smoke
```

### Cách 2 – Lệnh pytest
```bash
# Chạy tất cả
pytest tests\ -v

# Chạy theo từng flow
pytest tests/test_01_login.py -v
pytest tests/test_02_register.py -v
pytest tests/test_03_inventory.py -v
pytest tests/test_04_imports.py -v
pytest tests/test_05_returns.py -v

# Chạy theo marker
pytest -m "positive"          # Chỉ test positive
pytest -m "negative"          # Chỉ test negative
pytest -m "smoke"             # Chỉ smoke test
pytest -m "flow_login"        # Chỉ Flow 1

# Chạy song song (nếu cài pytest-xdist)
pytest tests\ -n 2
```

---

## 📊 Xem Report

Sau khi chạy, mở file HTML report:

| Report | Nội dung |
|--------|----------|
| `reports/report.html` | Tổng hợp tất cả 5 flow |
| `reports/report_login.html` | Chỉ Flow 1 – Đăng nhập |
| `reports/report_register.html` | Chỉ Flow 2 – Đăng ký |
| `reports/report_inventory.html` | Chỉ Flow 3 – Tồn kho |
| `reports/report_imports.html` | Chỉ Flow 4 – Nhập kho |
| `reports/report_returns.html` | Chỉ Flow 5 – Trả thiết bị |

---

## 🏷️ Markers (Nhãn phân loại)

| Marker | Ý nghĩa |
|--------|---------|
| `@pytest.mark.positive` | Test case đường hạnh phúc (Happy path) |
| `@pytest.mark.negative` | Test case âm tính (Invalid input) |
| `@pytest.mark.boundary` | Test case biên (Boundary) |
| `@pytest.mark.smoke` | Smoke test – chạy nhanh, kiểm tra cơ bản |
| `@pytest.mark.regression` | Regression test |
| `@pytest.mark.flow_login` | Thuộc Flow 1 – Đăng nhập |
| `@pytest.mark.flow_register` | Thuộc Flow 2 – Đăng ký |
| `@pytest.mark.flow_inventory` | Thuộc Flow 3 – Tồn kho |
| `@pytest.mark.flow_imports` | Thuộc Flow 4 – Nhập kho |
| `@pytest.mark.flow_returns` | Thuộc Flow 5 – Trả thiết bị |

---

## 🏗️ Kiến trúc POM

```
                ┌─────────────────────────────┐
                │         Test Scripts         │
                │  test_01 ... test_05.py      │
                └──────────────┬──────────────┘
                               │ sử dụng
                ┌──────────────▼──────────────┐
                │       Page Object Layer      │
                │  LoginPage, RegisterPage...  │
                └──────────────┬──────────────┘
                               │ kế thừa
                ┌──────────────▼──────────────┐
                │          BasePage            │
                │  (find, click, wait, toast)  │
                └──────────────┬──────────────┘
                               │ điều khiển
                ┌──────────────▼──────────────┐
                │   Selenium WebDriver (Chrome)│
                └──────────────┬──────────────┘
                               │ tương tác
                ┌──────────────▼──────────────┐
                │   MedEquip Web App           │
                │   http://localhost:8080      │
                └─────────────────────────────┘
```

---

## 💡 Lưu ý

- **Một số test sẽ `SKIP`** nếu không có dữ liệu (ví dụ: chưa có phiếu nhập kho).  
  Đây là hành vi bình thường – test sẽ chuyển sang `SKIPPED` thay vì `FAILED`.
- **Tài khoản test** phải đã được tạo và phê duyệt trong hệ thống.
- **Headless mode**: Đặt `HEADLESS = True` trong `utils/config.py` để chạy ẩn (không hiện cửa sổ trình duyệt).
