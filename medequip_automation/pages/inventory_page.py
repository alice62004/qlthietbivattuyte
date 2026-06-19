# -*- coding: utf-8 -*-
"""
InventoryPage – Page Object cho trang Tồn kho (/inventory)
"""
import time
from selenium.webdriver.common.by import By
from pages.base_page import BasePage
from utils.config import URLS


class InventoryPage(BasePage):
    """
    Page Object đại diện cho trang /inventory của MedEquip.
    Hỗ trợ: xem danh sách, tìm kiếm, lọc, xem chi tiết thiết bị.
    """

    # ── Locators – Header ─────────────────────────
    PAGE_HEADING    = (By.XPATH,
                       "//*[contains(text(),'Tồn kho') or contains(text(),'Danh sách thiết bị')]")
    SEARCH_INPUT    = (By.XPATH,
                       "//input[@placeholder and ("
                       "contains(@placeholder,'Tìm') or "
                       "contains(@placeholder,'tìm') or "
                       "contains(@placeholder,'Thiết bị') or "
                       "contains(@placeholder,'Search'))]")

    # ── Locators – Table / Card list ─────────────
    TABLE_ROWS      = (By.CSS_SELECTOR, "tbody tr")
    FIRST_ROW       = (By.CSS_SELECTOR, "tbody tr:first-child")
    NO_DATA_MSG     = (By.XPATH,
                       "//*[contains(text(),'Không có') or "
                       "contains(text(),'Chưa có') or "
                       "contains(text(),'trống')]")

    # ── Locators – Filter / Sort ──────────────────
    FILTER_BTNS     = (By.XPATH,
                       "//button[contains(text(),'Lọc') or "
                       "contains(text(),'Filter') or "
                       "contains(@class,'filter')]")
    SORT_HEADERS    = (By.CSS_SELECTOR, "thead th")

    # ── Locators – Detail Dialog ──────────────────
    DETAIL_DIALOG   = (By.XPATH,
                       "//div[@role='dialog'] | //*[contains(@class,'DialogContent')]")
    CLOSE_DIALOG    = (By.XPATH,
                       "//button[contains(@class,'DialogClose')] | "
                       "//div[@role='dialog']//button[contains(@aria-label,'close') or "
                       "contains(@aria-label,'Close') or contains(text(),'×')]")

    # ── Locators – Quantity chips ─────────────────
    LOW_STOCK_BADGE = (By.XPATH,
                       "//*[contains(text(),'Sắp hết') or "
                       "contains(@class,'destructive') or "
                       "contains(text(),'Cảnh báo')]")

    # ── Actions ───────────────────────────────────
    def open_inventory_page(self) -> "InventoryPage":
        """Mở trang tồn kho."""
        self.open(URLS["inventory"])
        self.is_element_present(*self.PAGE_HEADING, timeout=10)
        return self

    def search(self, keyword: str) -> "InventoryPage":
        """Nhập từ khóa vào ô tìm kiếm."""
        self.type_text(*self.SEARCH_INPUT, keyword)
        time.sleep(0.8)   # chờ debounce
        return self

    def clear_search(self) -> "InventoryPage":
        """Xóa nội dung tìm kiếm."""
        el = self.find_visible(*self.SEARCH_INPUT)
        el.clear()
        time.sleep(0.5)
        return self

    def click_first_row(self) -> "InventoryPage":
        """Nhấp vào hàng đầu tiên để mở chi tiết."""
        self.click(*self.FIRST_ROW)
        return self

    def close_dialog(self) -> "InventoryPage":
        """Đóng dialog chi tiết."""
        if self.is_element_visible(*self.CLOSE_DIALOG, timeout=3):
            self.click(*self.CLOSE_DIALOG)
        return self

    def click_row_by_index(self, index: int) -> "InventoryPage":
        """Nhấp vào hàng thứ n (0-based) trong bảng."""
        rows = self.find_all(*self.TABLE_ROWS)
        if index < len(rows):
            self.js_scroll_to(rows[index])
            rows[index].click()
        return self

    # ── Verifications ─────────────────────────────
    def is_on_inventory_page(self) -> bool:
        return "inventory" in self.get_current_url()

    def get_row_count(self) -> int:
        """Đếm số hàng dữ liệu trong bảng."""
        try:
            rows = self.find_all(*self.TABLE_ROWS)
            return len(rows)
        except Exception:
            return 0

    def is_table_empty(self) -> bool:
        """Kiểm tra bảng có trống không."""
        return self.is_element_visible(*self.NO_DATA_MSG, timeout=5) \
               or self.get_row_count() == 0

    def is_detail_dialog_open(self) -> bool:
        """Kiểm tra dialog chi tiết đang mở."""
        return self.is_element_visible(*self.DETAIL_DIALOG, timeout=5)

    def get_first_row_text(self) -> str:
        """Lấy text của hàng đầu tiên."""
        if self.is_element_visible(*self.FIRST_ROW, timeout=5):
            return self.get_text(*self.FIRST_ROW)
        return ""

    def has_low_stock_warning(self) -> bool:
        """Kiểm tra có thiết bị nào bị cảnh báo tồn kho thấp không."""
        return self.is_element_present(*self.LOW_STOCK_BADGE, timeout=5)

    def get_column_headers(self) -> list:
        """Lấy danh sách tên cột trong bảng."""
        try:
            headers = self.find_all(*self.SORT_HEADERS)
            return [h.text.strip() for h in headers if h.text.strip()]
        except Exception:
            return []
