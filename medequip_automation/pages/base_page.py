# -*- coding: utf-8 -*-
"""
BasePage (POM Base Class)
─────────────────────────
Lớp cha cho tất cả các Page Object.
Cung cấp các phương thức chờ đợi, tìm kiếm phần tử và tương tác phổ biến
để tránh lặp code ở các page object con.
"""
import time
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.common.by import By
from selenium.webdriver.remote.webdriver import WebDriver
from selenium.webdriver.remote.webelement import WebElement
from selenium.common.exceptions import (
    TimeoutException, NoSuchElementException, ElementNotInteractableException
)
from utils.config import EXPLICIT_WAIT


class BasePage:
    """Lớp cơ sở POM – chứa các helper dùng chung cho mọi page."""

    def __init__(self, driver: WebDriver):
        self.driver = driver
        self.wait   = WebDriverWait(driver, EXPLICIT_WAIT)

    # ──────────────────────────────────────────────
    #  Điều hướng
    # ──────────────────────────────────────────────
    def open(self, url: str) -> None:
        """Mở URL và đợi trang tải xong."""
        self.driver.get(url)

    def get_current_url(self) -> str:
        return self.driver.current_url

    def get_title(self) -> str:
        return self.driver.title

    def refresh(self) -> None:
        self.driver.refresh()

    # ──────────────────────────────────────────────
    #  Tìm kiếm phần tử – có chờ đợi
    # ──────────────────────────────────────────────
    def find(self, by: str, value: str) -> WebElement:
        """Chờ phần tử xuất hiện rồi trả về."""
        return self.wait.until(EC.presence_of_element_located((by, value)))

    def find_clickable(self, by: str, value: str) -> WebElement:
        """Chờ phần tử có thể nhấp rồi trả về."""
        return self.wait.until(EC.element_to_be_clickable((by, value)))

    def find_all(self, by: str, value: str):
        """Trả về danh sách tất cả phần tử khớp (sau khi ít nhất 1 xuất hiện)."""
        self.wait.until(EC.presence_of_element_located((by, value)))
        return self.driver.find_elements(by, value)

    def find_visible(self, by: str, value: str) -> WebElement:
        """Chờ phần tử hiển thị rồi trả về."""
        return self.wait.until(EC.visibility_of_element_located((by, value)))

    # ──────────────────────────────────────────────
    #  Thao tác với phần tử
    # ──────────────────────────────────────────────
    def click(self, by: str, value: str) -> None:
        """Chờ phần tử có thể nhấp rồi click."""
        self.find_clickable(by, value).click()

    def type_text(self, by: str, value: str, text: str) -> None:
        """Xóa nội dung cũ và nhập văn bản mới."""
        el = self.find_visible(by, value)
        el.clear()
        el.send_keys(text)

    def get_text(self, by: str, value: str) -> str:
        """Lấy text của phần tử."""
        return self.find_visible(by, value).text.strip()

    def is_element_present(self, by: str, value: str, timeout: float = 5) -> bool:
        """Kiểm tra phần tử có tồn tại trong DOM không (không raise exception)."""
        try:
            WebDriverWait(self.driver, timeout).until(
                EC.presence_of_element_located((by, value))
            )
            return True
        except TimeoutException:
            return False

    def is_element_visible(self, by: str, value: str, timeout: float = 5) -> bool:
        """Kiểm tra phần tử có hiển thị không."""
        try:
            WebDriverWait(self.driver, timeout).until(
                EC.visibility_of_element_located((by, value))
            )
            return True
        except TimeoutException:
            return False

    def wait_for_url_contains(self, partial_url: str, timeout: float = 10) -> bool:
        """Chờ URL chứa chuỗi nhất định."""
        try:
            WebDriverWait(self.driver, timeout).until(
                EC.url_contains(partial_url)
            )
            return True
        except TimeoutException:
            return False

    def wait_for_element_disappear(self, by: str, value: str, timeout: float = 10) -> bool:
        """Chờ phần tử biến mất khỏi DOM."""
        try:
            WebDriverWait(self.driver, timeout).until(
                EC.invisibility_of_element_located((by, value))
            )
            return True
        except TimeoutException:
            return False

    # ──────────────────────────────────────────────
    #  JavaScript helpers
    # ──────────────────────────────────────────────
    def js_click(self, element: WebElement) -> None:
        """Click bằng JavaScript (dùng khi element bị che khuất)."""
        self.driver.execute_script("arguments[0].click();", element)

    def js_scroll_to(self, element: WebElement) -> None:
        """Cuộn trang đến phần tử."""
        self.driver.execute_script("arguments[0].scrollIntoView({block:'center'});", element)

    def clear_storage(self) -> None:
        """Xóa localStorage và sessionStorage (dùng giữa các test case)."""
        self.driver.execute_script("window.localStorage.clear(); window.sessionStorage.clear();")

    # ──────────────────────────────────────────────
    #  Shadcn UI – Select (dropdown đặc biệt)
    # ──────────────────────────────────────────────
    def shadcn_select(self, trigger_xpath: str, option_text: str) -> None:
        """
        Mở Shadcn Select dropdown bằng XPath của trigger button,
        sau đó chọn option theo text hiển thị.
        """
        trigger = self.find_clickable(By.XPATH, trigger_xpath)
        self.js_scroll_to(trigger)
        trigger.click()
        time.sleep(0.4)
        option_xpath = f"//div[@role='option'][contains(., '{option_text}')]"
        option = self.find_clickable(By.XPATH, option_xpath)
        option.click()
        time.sleep(0.3)

    # ──────────────────────────────────────────────
    #  Toast / Notification helpers
    # ──────────────────────────────────────────────
    def wait_for_toast(self, partial_text: str = None, timeout: float = 10) -> str:
        """
        Chờ toast notification xuất hiện và trả về text của nó.
        Nếu partial_text được truyền, kiểm tra toast có chứa text đó không.
        """
        # Sonner toast hoặc shadcn Toaster
        toast_locators = [
            (By.CSS_SELECTOR, "[data-sonner-toast]"),
            (By.CSS_SELECTOR, "[data-radix-toast-viewport] li"),
            (By.XPATH, "//div[contains(@class,'toast')]"),
        ]
        for by, loc in toast_locators:
            try:
                el = WebDriverWait(self.driver, timeout).until(
                    EC.presence_of_element_located((by, loc))
                )
                text = el.text.strip()
                if partial_text:
                    assert partial_text.lower() in text.lower(), \
                        f"Toast text '{text}' không chứa '{partial_text}'"
                return text
            except (TimeoutException, AssertionError):
                continue
        raise TimeoutException(f"Không tìm thấy toast notification sau {timeout}s")
