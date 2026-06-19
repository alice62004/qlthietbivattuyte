# -*- coding: utf-8 -*-
"""
conftest.py – Cấu hình pytest, fixtures dùng chung
─────────────────────────────────────────────────────
Fixtures:
  driver          – WebDriver instance (scope=function, mỗi test 1 driver)
  logged_in_admin – driver đã đăng nhập sẵn với tài khoản ADMIN
  logged_in_warehouse – driver đã đăng nhập với tài khoản NV_KHO
"""
import os
import sys
import pytest
from selenium import webdriver
from selenium.webdriver.chrome.service import Service as ChromeService
from selenium.webdriver.firefox.service import Service as FirefoxService
from webdriver_manager.chrome import ChromeDriverManager
from webdriver_manager.firefox import GeckoDriverManager

# Thêm thư mục gốc vào sys.path để import pages/utils không bị lỗi
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
if ROOT not in sys.path:
    sys.path.insert(0, ROOT)

from utils.config import BROWSER, HEADLESS, IMPLICIT_WAIT, PAGE_LOAD_WAIT, CREDENTIALS, URLS
from pages.login_page import LoginPage


# ──────────────────────────────────────────────────────────────────
#  WebDriver fixture
# ──────────────────────────────────────────────────────────────────
@pytest.fixture(scope="function")
def driver():
    """
    Khởi tạo WebDriver cho mỗi test case.
    Tự động đóng trình duyệt sau khi test kết thúc.
    """
    _driver = _create_driver()
    yield _driver
    _driver.quit()


def _create_driver():
    """Factory tạo WebDriver dựa theo cấu hình BROWSER trong config.py."""
    if BROWSER.lower() == "chrome":
        options = webdriver.ChromeOptions()
        if HEADLESS:
            options.add_argument("--headless=new")
        options.add_argument("--start-maximized")
        options.add_argument("--disable-gpu")
        options.add_argument("--no-sandbox")
        options.add_argument("--disable-dev-shm-usage")
        options.add_argument("--disable-extensions")
        options.add_experimental_option("excludeSwitches", ["enable-logging"])
        service = ChromeService(ChromeDriverManager().install())
        d = webdriver.Chrome(service=service, options=options)
    elif BROWSER.lower() in ("firefox", "gecko"):
        options = webdriver.FirefoxOptions()
        if HEADLESS:
            options.add_argument("--headless")
        service = FirefoxService(GeckoDriverManager().install())
        d = webdriver.Firefox(service=service, options=options)
        d.maximize_window()
    else:
        raise ValueError(f"BROWSER không hợp lệ: '{BROWSER}'. Dùng 'chrome' hoặc 'firefox'.")

    d.implicitly_wait(IMPLICIT_WAIT)
    d.set_page_load_timeout(PAGE_LOAD_WAIT)
    return d


# ──────────────────────────────────────────────────────────────────
#  Logged-in fixtures
# ──────────────────────────────────────────────────────────────────
def _login_as(driver_instance, role_key: str):
    """Helper nội bộ: đăng nhập với tài khoản cho trước."""
    cred = CREDENTIALS[role_key]
    login_page = LoginPage(driver_instance)
    login_page.open_login_page()
    login_page.login(cred["email"], cred["password"])
    # Chờ dashboard hoặc URL chuyển đổi
    login_page.wait_for_url_contains("/", timeout=10)
    return driver_instance


@pytest.fixture(scope="function")
def logged_in_admin(driver):
    """Driver đã đăng nhập sẵn với tài khoản ADMIN."""
    return _login_as(driver, "admin")


@pytest.fixture(scope="function")
def logged_in_warehouse(driver):
    """Driver đã đăng nhập sẵn với tài khoản NV_KHO."""
    return _login_as(driver, "warehouse")


@pytest.fixture(scope="function")
def logged_in_manager(driver):
    """Driver đã đăng nhập sẵn với tài khoản QL_KHO."""
    return _login_as(driver, "manager")


@pytest.fixture(scope="function")
def logged_in_dept_head(driver):
    """Driver đã đăng nhập sẵn với tài khoản TRUONG_KHOA."""
    return _login_as(driver, "department_head")


# ──────────────────────────────────────────────────────────────────
#  Pytest hooks
# ──────────────────────────────────────────────────────────────────
def pytest_configure(config):
    """Thêm markers tùy chỉnh vào pytest."""
    config.addinivalue_line("markers", "positive: test case đường hạnh phúc (happy path)")
    config.addinivalue_line("markers", "negative: test case âm tính (invalid input)")
    config.addinivalue_line("markers", "boundary: test case biên")
    config.addinivalue_line("markers", "smoke: test case chạy nhanh kiểm tra cơ bản")
    config.addinivalue_line("markers", "regression: test case hồi quy")
    config.addinivalue_line("markers", "flow_login: luồng 1 – Đăng nhập")
    config.addinivalue_line("markers", "flow_register: luồng 2 – Đăng ký")
    config.addinivalue_line("markers", "flow_inventory: luồng 3 – Tồn kho")
    config.addinivalue_line("markers", "flow_imports: luồng 4 – Nhập kho")
    config.addinivalue_line("markers", "flow_returns: luồng 5 – Trả thiết bị")
