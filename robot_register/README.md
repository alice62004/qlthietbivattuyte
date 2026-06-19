# MedEquip - Robot Framework Registration Test Suite

Thư mục này chứa bộ kịch bản kiểm thử tự động (Automation Test Suite) sử dụng **Robot Framework** và **SeleniumLibrary** để kiểm thử chức năng Đăng ký tài khoản (`/register`). Các kịch bản được ánh xạ trực tiếp từ 20 test cases trong tài liệu [Test case form đk.xlsx](file:///d:/MONHOC/THUC_TAP_TOT_NGHIEP/MedEquip3/MedEquip/Test case form đk.xlsx).

---

## Danh sách tệp tin

1. **`register_tests.robot`**: Tập lệnh Robot Framework chứa 20 test cases từ `TC-REG-001` đến `TC-REG-020`.
2. **`requirements.txt`**: Khai báo các thư viện Python phụ thuộc cần thiết.
3. **`run_tests.bat`**: Tập lệnh hỗ trợ tự động cài đặt thư viện và kích hoạt chạy kiểm thử nhanh.

---

## Hướng dẫn sử dụng

### Bước 1: Khởi động Server & Client
Đảm bảo dự án MedEquip đang chạy (Backend và Frontend) qua cổng mặc định `http://localhost:8080/`. Bạn có thể sử dụng file `run.bat` ở thư mục gốc để khởi động hệ thống.

### Bước 2: Chạy kiểm thử tự động
Bạn có thể chạy trực tiếp bằng cách **Double-Click vào tệp `run_tests.bat`** hoặc mở terminal tại thư mục này và chạy các lệnh sau:

1. **Cài đặt thư viện phụ thuộc:**
   ```bash
   pip install -r requirements.txt
   ```
2. **Thực thi bộ test:**
   ```bash
   robot register_tests.robot
   ```

---

## Xem báo cáo kết quả (Reports)

Sau khi bộ kiểm thử hoàn thành, Robot Framework sẽ tự động xuất ra các file báo cáo dạng giao diện web trực quan nằm ngay trong thư mục này:
- **`report.html`**: Tổng quan về kết quả chạy test, tỷ lệ Pass/Fail, thời gian chạy và biểu đồ trực quan.
- **`log.html`**: Chi tiết từng bước thực thi (Keywords, Input text, Clicks) của từng test case, giúp dễ dàng debug khi có lỗi.

### Lưu ý về kết quả chạy test:
Một số test case trong bộ test sẽ cho trạng thái **FAIL** (Ví dụ: tên 1 ký tự, tên chứa số, mật khẩu thiếu chữ thường). Điều này là hoàn toàn chính xác và khớp với tài liệu thiết kế test case trong Excel, bởi hệ thống hiện tại chưa cài đặt bộ kiểm duyệt dữ liệu (validation) cho các trường hợp đặc biệt này ở phía Frontend/Backend, dẫn đến việc đăng ký thành công ngoài mong đợi (phát sinh bug). Bộ test Robot Framework đóng vai trò phát hiện các lỗi hồi quy này.
