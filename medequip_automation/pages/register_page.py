# -*- coding: utf-8 -*-
"""
RegisterPage – Page Object cho trang đăng ký (/register)
"""
import time
from selenium.webdriver.common.by import By
from pages.base_page import BasePage
from utils.config import URLS


class RegisterPage(BasePage):
    """
    Page Object đại diện cho trang /register của MedEquip.
    Form đăng ký sử dụng Shadcn UI components (Select, Input).
    """

    # ── Locators ──────────────────────────────────
    HOTEN_INPUT     = (By.ID, "hoTen")
    EMAIL_INPUT     = (By.ID, "email")
    PHONE_INPUT     = (By.ID, "soDienThoai")
    PASSWORD_INPUT  = (By.ID, "password")
    CONFIRM_INPUT   = (By.ID, "confirmPassword")
    SUBMIT_BTN      = (By.CSS_SELECTOR, "button[type='submit']")

    # Shadcn Select triggers (dựa theo label)
    ROLE_TRIGGER    = (By.XPATH,
                       "//label[contains(text(),'Vai trò')]/following-sibling::button | "
                       "//label[contains(text(),'vai trò')]/following-sibling::button")
    DEPT_TRIGGER    = (By.XPATH,
                       "//label[contains(text(),'Khoa')]/following-sibling::button")

    # Thông báo
    SUCCESS_MSG     = (By.XPATH, "//p[contains(@class,'text-green')]")
    ERROR_MSG       = (By.XPATH,
                       "//div[contains(@class,'text-destructive')]//p | "
                       "//*[contains(@class,'text-destructive') and not(button)]")
    LOGIN_LINK      = (By.XPATH, "//a[contains(@href,'/login')]")

    # ── Actions ───────────────────────────────────
    def open_register_page(self) -> "RegisterPage":
        """Mở trang đăng ký."""
        self.open(URLS["register"])
        self.find_visible(*self.HOTEN_INPUT)
        return self

    def enter_full_name(self, name: str) -> "RegisterPage":
        self.type_text(*self.HOTEN_INPUT, name)
        return self

    def enter_email(self, email: str) -> "RegisterPage":
        self.type_text(*self.EMAIL_INPUT, email)
        return self

    def enter_phone(self, phone: str) -> "RegisterPage":
        self.type_text(*self.PHONE_INPUT, phone)
        return self

    def select_role(self, role_text: str) -> "RegisterPage":
        """Chọn vai trò từ Shadcn Select."""
        trigger = self.find_clickable(*self.ROLE_TRIGGER)
        self.js_scroll_to(trigger)
        trigger.click()
        time.sleep(0.4)
        opt = self.find_clickable(
            By.XPATH, f"//div[@role='option'][contains(., '{role_text}')]"
        )
        opt.click()
        time.sleep(0.3)
        return self

    def select_department(self, dept_text: str) -> "RegisterPage":
        """Chọn khoa từ Shadcn Select (chỉ xuất hiện khi vai trò = Trưởng Khoa)."""
        trigger = self.find_clickable(*self.DEPT_TRIGGER)
        self.js_scroll_to(trigger)
        trigger.click()
        time.sleep(0.4)
        opt = self.find_clickable(
            By.XPATH, f"//div[@role='option'][contains(., '{dept_text}')]"
        )
        opt.click()
        time.sleep(0.3)
        return self

    def enter_password(self, password: str) -> "RegisterPage":
        self.type_text(*self.PASSWORD_INPUT, password)
        return self

    def enter_confirm_password(self, password: str) -> "RegisterPage":
        self.type_text(*self.CONFIRM_INPUT, password)
        return self

    def click_submit(self) -> "RegisterPage":
        self.click(*self.SUBMIT_BTN)
        time.sleep(1.5)
        return self

    def fill_and_submit(
        self,
        full_name: str,
        email: str,
        phone: str,
        role: str,
        department: str,
        password: str,
        confirm_password: str,
    ) -> "RegisterPage":
        """
        Điền đầy đủ form đăng ký và nhấn Submit.
        Bỏ qua trường nếu giá trị rỗng.
        """
        if full_name:
            self.enter_full_name(full_name)
        if email:
            self.enter_email(email)
        if phone:
            self.enter_phone(phone)
        if role:
            self.select_role(role)
        if department:
            self.select_department(department)
        if password:
            self.enter_password(password)
        if confirm_password:
            self.enter_confirm_password(confirm_password)
        self.click_submit()
        return self

    # ── Verifications ─────────────────────────────
    def is_register_page(self) -> bool:
        return "register" in self.get_current_url()

    def is_success(self) -> bool:
        return self.is_element_visible(*self.SUCCESS_MSG, timeout=8)

    def get_success_message(self) -> str:
        if self.is_element_visible(*self.SUCCESS_MSG, timeout=8):
            return self.get_text(*self.SUCCESS_MSG)
        return ""

    def has_error(self) -> bool:
        return self.is_element_visible(*self.ERROR_MSG, timeout=6)

    def get_error_message(self) -> str:
        if self.is_element_visible(*self.ERROR_MSG, timeout=6):
            return self.get_text(*self.ERROR_MSG)
        return ""

    def is_still_on_register_page(self) -> bool:
        """Dùng để verify browser blocked submit (vẫn ở trang register)."""
        return "register" in self.get_current_url()

    def click_login_link(self) -> None:
        self.click(*self.LOGIN_LINK)
