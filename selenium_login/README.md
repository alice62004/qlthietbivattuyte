# Hướng dẫn Từng Bước Chạy Script Tự động Đăng nhập (Python Selenium)

Để chạy script tự động đăng nhập thành công và tránh lỗi kết nối, bạn hãy thực hiện theo đúng 4 bước dưới đây:

---

### Bước 1: Cài đặt thư viện Python cần thiết
Mở Terminal (hoặc Command Prompt) trên máy tính của bạn, di chuyển tới thư mục `selenium_login` và chạy lệnh sau để cài đặt Selenium cùng công cụ quản lý Driver tự động:

```bash
pip install selenium webdriver-manager
```

> [!TIP]
> Thư viện `webdriver-manager` sẽ tự động phát hiện phiên bản Google Chrome hiện tại trên máy bạn và tải Driver phù hợp. Bạn không cần tải hay copy file `chromedriver.exe` thủ công nữa.

---

### Bước 2: Khởi động dự án MedEquip (Bật Server & Client)
Script tự động đăng nhập cần trang web đang hoạt động để truy cập. Nếu dự án chưa chạy, bạn sẽ gặp lỗi `net::ERR_CONNECTION_REFUSED`.

1. Truy cập vào thư mục gốc của dự án **`MedEquip`**.
2. Tìm và click đúp chuột vào file **`run.bat`** để khởi động dự án.
3. Chờ 3 giây để hệ thống khởi chạy cả Server lẫn Client và tự động mở trang web trên trình duyệt tại địa chỉ `http://localhost:8080/`.

---

### Bước 3: Cấu hình tài khoản đăng nhập (Tùy chọn)
Mở file [login_automation.py](file:///d:/MONHOC/THUC_TAP_TOT_NGHIEP/MedEquip3/MedEquip/selenium_login/login_automation.py) trong trình soạn thảo code của bạn. Tại phần đầu của hàm `run_auto_login()`, bạn có thể thay đổi các thông số sau:

* **`TARGET_URL`**: Đường dẫn trang đăng nhập (Mặc định là `http://localhost:8080`).
* **`USERNAME`**: Tài khoản đăng nhập (Mặc định là `admin@benhvien.vn`).
* **`PASSWORD`**: Mật khẩu đăng nhập (Mặc định là `123456`).

---

### Bước 4: Chạy script tự động đăng nhập
Sau khi dự án đã khởi chạy ở Bước 2, bạn mở Terminal tại thư mục `selenium_login` và chạy lệnh sau:

```bash
python login_automation.py
```

*Một cửa sổ Chrome tự động sẽ mở lên, truy cập vào trang web, tự động điền Email, Password, click nút Đăng nhập và hiển thị kết quả thành công.*

---

## 📌 Các cách định vị phần tử trong Selenium (Locators) được sử dụng
Trong code [login_automation.py](file:///d:/MONHOC/THUC_TAP_TOT_NGHIEP/MedEquip3/MedEquip/selenium_login/login_automation.py), bạn sẽ thấy các ví dụ minh họa cách định vị phần tử HTML để Selenium tương tác:

1. **ID (`By.ID`)**: Nhanh nhất và chính xác nhất nếu phần tử có ID duy nhất.
   - *Ví dụ*: `(By.ID, "email")`
2. **CSS Selector (`By.CSS_SELECTOR`)**: Rất mạnh mẽ, linh hoạt và được khuyên dùng nhất (Script hiện tại đang dùng cách này).
   - *Ví dụ*: `(By.CSS_SELECTOR, "input[type='email']")`
3. **XPath (`By.XPATH`)**: Dùng cho cấu trúc trang phức tạp hoặc cần tìm theo chữ hiển thị.
   - *Ví dụ*: `(By.XPATH, "//input[@placeholder='Email']")`
4. **Name (`By.NAME`)**: Tìm theo thuộc tính `name` của thẻ.
   - *Ví dụ*: `(By.NAME, "password")`
