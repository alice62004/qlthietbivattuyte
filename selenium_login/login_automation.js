import { Builder, By, until } from 'selenium-webdriver';
import chrome from 'selenium-webdriver/chrome.js';

async function runAutoLogin() {
  // -------------------------------------------------------------
  // 1. CẤU HÌNH THÔNG TIN ĐĂNG NHẬP & TRANG WEB
  // -------------------------------------------------------------
  const TARGET_URL = 'http://localhost:8080/login'; // Ví dụ: Trang đăng nhập MedEquip
  const USERNAME = 'admin@benhvien.vn';
  const PASSWORD = '123456';

  // -------------------------------------------------------------
  // 2. KHỞI TẠO BROWSER (CHROME) TỰ ĐỘNG
  // -------------------------------------------------------------
  console.log('Đang khởi tạo Chrome Driver...');
  let options = new chrome.Options();
  // options.addArguments('--headless'); // Bỏ comment nếu muốn chạy ẩn danh không hiện cửa sổ
  options.addArguments('--start-maximized');
  options.addArguments('--disable-gpu');

  // Khởi tạo driver cho Chrome
  let driver = await new Builder()
    .forBrowser('chrome')
    .setChromeOptions(options)
    .build();

  try {
    // -------------------------------------------------------------
    // 3. TRUY CẬP TRANG WEB
    // -------------------------------------------------------------
    console.log(`Đang truy cập trang web: ${TARGET_URL}`);
    await driver.get(TARGET_URL);

    // -------------------------------------------------------------
    // 4. XÁC ĐỊNH VÀ PHÂN LOẠI CÁC CÁCH ĐỊNH VỊ PHẦN TỬ (LOCATORS)
    // -------------------------------------------------------------
    // Ví dụ về các cách tìm phần tử nhập liệu:
    //
    // A. Định vị bằng ID:
    // let usernameField = await driver.wait(until.elementLocated(By.id('email')), 10000);
    //
    // B. Định vị bằng CSS Selector (Khuyên dùng):
    // let usernameField = await driver.wait(until.elementLocated(By.css("input[type='email']")), 10000);
    //
    // C. Định vị bằng XPath:
    // let usernameField = await driver.wait(until.elementLocated(By.xpath("//input[@placeholder='Email']")), 10000);

    console.log('Đang tìm kiếm các ô nhập liệu và nút đăng nhập...');
    
    // Tìm các ô nhập liệu bằng CSS Selector
    let usernameField = await driver.wait(
      until.elementLocated(By.css("input[type='email'], input[placeholder*='email'], input[name='email']")),
      10000
    );
    let passwordField = await driver.findElement(By.css("input[type='password'], input[name='password']"));
    let loginButton = await driver.findElement(By.css("button[type='submit']"));

    // -------------------------------------------------------------
    // 5. THỰC HIỆN ĐIỀN THÔNG TIN VÀ NHẤN NÚT (CLICK, TYPE, SUBMIT)
    // -------------------------------------------------------------
    console.log('Đang nhập tài khoản...');
    await usernameField.clear();                 // Xóa text cũ
    await usernameField.sendKeys(USERNAME);      // Gõ username (Type)

    console.log('Đang nhập mật khẩu...');
    await passwordField.clear();
    await passwordField.sendKeys(PASSWORD);      // Gõ password (Type)

    console.log('Đang nhấn nút Đăng nhập...');
    await loginButton.click();                   // Nhấp chuột (Click)

    // -------------------------------------------------------------
    // 6. KIỂM TRA ĐĂNG NHẬP THÀNH CÔNG
    // -------------------------------------------------------------
    console.log('Chờ xác nhận đăng nhập thành công...');
    
    // Đợi 3 giây để hệ thống thực hiện chuyển trang
    await driver.sleep(3000);

    let currentUrl = await driver.getCurrentUrl();
    console.log(`URL hiện tại sau khi login: ${currentUrl}`);

    if (!currentUrl.includes('auth') && !currentUrl.includes('login')) {
      console.log('🎉 ĐĂNG NHẬP THÀNH CÔNG!');
    } else {
      console.log('❌ Đăng nhập thất bại hoặc đang chờ xác thực. Hãy kiểm tra lại tài khoản.');
    }

    // Giữ trình duyệt hiển thị trong 5 giây trước khi đóng
    console.log('Giữ trình duyệt mở trong 5 giây...');
    await driver.sleep(5000);

  } catch (error) {
    console.error('❌ Có lỗi xảy ra trong quá trình chạy script JS:', error);
  } finally {
    console.log('Đóng trình duyệt...');
    await driver.quit();
  }
}

runAutoLogin();
