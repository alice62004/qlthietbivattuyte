# -*- coding: utf-8 -*-
"""
LoginPage – Page Object cho trang đăng nhập (/login)
"""
from selenium.webdriver.common.by import By
from pages.base_page import BasePage
from utils.config import URLS


class LoginPage(BasePage):
    """
    Page Object đại diện cho trang /login của MedEquip.

    Locators được định nghĩa theo chuẩn POM:
    tên hằng số SCREAMING_SNAKE_CASE chứa tuple (By.*, selector).
    """

    # ── Locators ──────────────────────────────────
    EMAIL_INPUT    = (By.CSS_SELECTOR, "input[type='email'], input[name='email']")
    PASSWORD_INPUT = (By.CSS_SELECTOR, "input[type='password'], input[name='password']")
    SUBMIT_BTN     = (By.CSS_SELECTOR, "button[type='submit']")
    ERROR_MSG      = (By.XPATH,
                      "//p[contains(@class,'text-destructive')] | "
                      "//div[contains(@class,'text-destructive')]//p | "
                      "//*[contains(@class,'text-red')]")
    DASHBOARD_MARK = (By.XPATH,
                      "//*[contains(text(),'Dashboard')] | "
                      "//*[contains(text(),'Kho Bệnh viện')] | "
                      "//*[contains(text(),'Tổng quan')]")
    REGISTER_LINK  = (By.XPATH, "//a[contains(@href,'/register')]")
    EMAIL_LABEL    = (By.XPATH, "//label[contains(text(),'Email') or contains(text(),'email')]")

    # ── Actions ───────────────────────────────────
    def open_login_page(self) -> "LoginPage":
        """Mở trang đăng nhập."""
        self.open(URLS["login"])
        self.find_visible(*self.EMAIL_INPUT)
        return self

    def enter_email(self, email: str) -> "LoginPage":
        self.type_text(*self.EMAIL_INPUT, email)
        return self

    def enter_password(self, password: str) -> "LoginPage":
        self.type_text(*self.PASSWORD_INPUT, password)
        return self

    def click_submit(self) -> "LoginPage":
        self.click(*self.SUBMIT_BTN)
        return self

    def login(self, email: str, password: str) -> "LoginPage":
        """Thực hiện toàn bộ luồng đăng nhập."""
        self.enter_email(email)
        self.enter_password(password)
        self.click_submit()
        return self

    def click_register_link(self) -> None:
        """Nhấp vào liên kết 'Đăng ký' trên trang login."""
        self.click(*self.REGISTER_LINK)

    # ── Verifications ─────────────────────────────
    def is_login_page(self) -> bool:
        """Kiểm tra đang ở trang login."""
        return "login" in self.get_current_url()

    def is_logged_in(self) -> bool:
        """Kiểm tra đăng nhập thành công – URL chuyển về dashboard."""
        return self.wait_for_url_contains("/") and \
               "login" not in self.get_current_url()

    def wait_for_dashboard(self) -> bool:
        """Chờ dashboard xuất hiện sau khi đăng nhập thành công."""
        return self.is_element_present(*self.DASHBOARD_MARK, timeout=10)

    def get_error_message(self) -> str:
        """Lấy nội dung thông báo lỗi (nếu có)."""
        if self.is_element_visible(*self.ERROR_MSG, timeout=5):
            return self.get_text(*self.ERROR_MSG)
        return ""

    def has_error(self) -> bool:
        """Kiểm tra có thông báo lỗi không."""
        return self.is_element_visible(*self.ERROR_MSG, timeout=5)

    def is_submit_button_disabled(self) -> bool:
        """Kiểm tra nút Submit có bị disabled không."""
        btn = self.find(*self.SUBMIT_BTN)
        return not btn.is_enabled()

    def get_email_field_value(self) -> str:
        return self.find(*self.EMAIL_INPUT).get_attribute("value") or ""

    def get_password_field_value(self) -> str:
        return self.find(*self.PASSWORD_INPUT).get_attribute("value") or ""
