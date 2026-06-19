# -*- coding: utf-8 -*-
import time
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager

def run_auto_login():
    # -------------------------------------------------------------
    # 1. CẤU HÌNH THÔNG TIN ĐĂNG NHẬP & TRANG WEB
    # -------------------------------------------------------------
    TARGET_URL = "http://localhost:8080/login"  # Trang đăng nhập MedEquip (Trang chủ)
    USERNAME = "admin@benhvien.vn"
    PASSWORD = "123456"

    # -------------------------------------------------------------
    # 2. KHỞI TẠO BROWSER (CHROME) TỰ ĐỘNG
    # -------------------------------------------------------------
    print("Đang khởi tạo Chrome Driver...")
    options = webdriver.ChromeOptions()
    # options.add_argument("--headless") # Bỏ comment nếu muốn chạy ẩn danh không hiện cửa sổ
    options.add_argument("--start-maximized") # Mở rộng toàn màn hình
    options.add_argument("--disable-gpu")
    
    # webdriver_manager sẽ tự động tải và cấu hình Driver tương thích với phiên bản Chrome máy bạn
    driver = webdriver.Chrome(service=Service(ChromeDriverManager().install()), options=options)
    
    try:
        # -------------------------------------------------------------
        # 3. TRUY CẬP TRANG WEB
        # -------------------------------------------------------------
        print(f"Đang truy cập trang web: {TARGET_URL}")
        driver.get(TARGET_URL)
        
        # Chờ tối đa 10 giây cho đến khi trang tải xong và tìm thấy ô nhập liệu
        wait = WebDriverWait(driver, 10)

        # -------------------------------------------------------------
        # 4. XÁC ĐỊNH VÀ PHÂN LOẠI CÁC CÁCH ĐỊNH VỊ PHẦN TỬ (LOCATORS)
        # -------------------------------------------------------------
        # Dưới đây là các ví dụ về cách tìm kiếm ô nhập email/username:
        #
        # A. Định vị bằng ID:
        # username_field = wait.until(EC.presence_of_element_located((By.ID, "email")))
        #
        # B. Định vị bằng CSS Selector (Khuyên dùng, rất mạnh mẽ và phổ biến):
        # username_field = wait.until(EC.presence_of_element_located((By.CSS_SELECTOR, "input[type='email']")))
        #
        # C. Định vị bằng XPath (Mạnh mẽ nhất, dùng khi cấu trúc trang phức tạp):
        # username_field = wait.until(EC.presence_of_element_located((By.XPATH, "//input[@placeholder='Email']")))
        #
        # D. Định vị bằng Name attribute:
        # username_field = wait.until(EC.presence_of_element_located((By.NAME, "email")))

        print("Đang tìm kiếm các ô nhập liệu và nút đăng nhập...")
        
        # Thực tế ở trang MedEquip sử dụng CSS Selector để định vị các ô:
        # Chúng ta dùng CSS Selector tương ứng với cấu trúc form đăng nhập:
        username_field = wait.until(EC.presence_of_element_located((By.CSS_SELECTOR, "input[type='email'], input[placeholder*='email'], input[name='email']")))
        password_field = driver.find_element(By.CSS_SELECTOR, "input[type='password'], input[name='password']")
        login_button = driver.find_element(By.CSS_SELECTOR, "button[type='submit']")

        # -------------------------------------------------------------
        # 5. THỰC HIỆN ĐIỀN THÔNG TIN VÀ NHẤN NÚT (CLICK, TYPE, SUBMIT)
        # -------------------------------------------------------------
        print("Đang nhập tài khoản...")
        username_field.clear()                  # Xóa nội dung cũ nếu có
        username_field.send_keys(USERNAME)      # Nhập username (Type)

        print("Đang nhập mật khẩu...")
        password_field.clear()
        password_field.send_keys(PASSWORD)      # Nhập password (Type)

        print("Đang nhấn nút Đăng nhập...")
        # Cách 1: Click trực tiếp vào nút đăng nhập
        login_button.click()
        
        # Cách 2: Hoặc nhấn Enter từ bàn phím (Submit)
        # password_field.send_keys(Keys.RETURN)

        # -------------------------------------------------------------
        # 6. KIỂM TRA ĐĂNG NHẬP THÀNH CÔNG
        # -------------------------------------------------------------
        print("Chờ xác nhận đăng nhập thành công...")
        try:
            # Chờ sự xuất hiện của nút "Đăng xuất" hoặc chữ "Kho Bệnh viện" trong giao diện sau khi đăng nhập thành công
            wait.until(EC.presence_of_element_located((By.XPATH, "//*[contains(text(), 'Đăng xuất')] | //*[contains(text(), 'Kho Bệnh viện')]")))
            print("🎉 ĐĂNG NHẬP THÀNH CÔNG! Đã phát hiện giao diện Dashboard.")
        except Exception:
            print("❌ Đăng nhập thất bại hoặc tải trang quá lâu. Không tìm thấy giao diện Dashboard (nút Đăng xuất).")

        # Giữ trình duyệt hiển thị trong 5 giây trước khi đóng để kiểm tra kết quả trực quan
        print("Giữ trình duyệt mở trong 5 giây...")
        time.sleep(5)

    except Exception as e:
        print(f"❌ Có lỗi xảy ra trong quá trình chạy script: {str(e)}")
        
    finally:
        print("Đóng trình duyệt...")
        driver.quit()

if __name__ == "__main__":
    run_auto_login()
