# -*- coding: utf-8 -*-
"""
ImportsPage – Page Object cho trang Nhập kho (/imports)
"""
import time
from selenium.webdriver.common.by import By
from pages.base_page import BasePage
from utils.config import URLS


class ImportsPage(BasePage):
    """
    Page Object đại diện cho trang /imports của MedEquip.
    Hỗ trợ: xem lịch sử nhập kho, tìm kiếm, mở rộng phiếu, duyệt/từ chối.
    """

    # ── Locators – Header ─────────────────────────
    PAGE_HEADING        = (By.XPATH,
                           "//*[contains(text(),'Nhập kho')]")
    CREATE_BTN          = (By.XPATH,
                           "//button[contains(., 'Tạo phiếu nhập') or "
                           "contains(., 'Tạo phiếu')]")

    # ── Locators – Search ─────────────────────────
    SEARCH_PHIEU        = (By.XPATH,
                           "//input[@placeholder and contains(@placeholder,'Mã phiếu')]")
    SEARCH_THIETBI      = (By.XPATH,
                           "//input[@placeholder and ("
                           "contains(@placeholder,'Thiết bị') or "
                           "contains(@placeholder,'nhà cung cấp'))]")

    # ── Locators – Import List ────────────────────
    PHIEU_CARDS         = (By.XPATH,
                           "//div[contains(@class,'border') and contains(@class,'rounded-xl') "
                           "and .//span[contains(@class,'font-mono')]]")
    FIRST_PHIEU         = (By.XPATH,
                           "(//div[contains(@class,'border') and contains(@class,'rounded-xl')])[1]")
    EXPAND_FIRST_ROW    = (By.XPATH,
                           "(//div[@class and contains(@class,'cursor-pointer')])[1]")

    # Status badges
    STATUS_CHO_DUYET    = (By.XPATH,
                           "//*[contains(text(),'Chờ duyệt')]")
    STATUS_DA_DUYET     = (By.XPATH,
                           "//*[contains(text(),'Đã nhập') or contains(text(),'Đã duyệt')]")
    STATUS_TU_CHOI      = (By.XPATH,
                           "//*[contains(text(),'Từ chối')]")

    # ── Locators – Expanded Detail ────────────────
    APPROVE_BTN         = (By.XPATH,
                           "//button[contains(text(),'Duyệt nhập kho')]")
    REJECT_BTN          = (By.XPATH,
                           "//button[contains(text(),'Từ chối')]")
    REJECT_REASON_INPUT = (By.XPATH,
                           "//input[@placeholder and contains(@placeholder,'lý do')]")
    CONFIRM_REJECT_BTN  = (By.XPATH,
                           "//button[contains(text(),'Xác nhận từ chối')]")
    DELETE_BTN          = (By.XPATH,
                           "//button[contains(., 'Xóa lịch sử')]")
    DELETE_CONFIRM_BTN  = (By.XPATH,
                           "//button[contains(text(),'Xác nhận xóa') and not(@disabled)]")

    # ── Locators – Create Dialog ──────────────────
    CREATE_DIALOG       = (By.XPATH,
                           "//div[@role='dialog']//h2[contains(text(),'Tạo phiếu nhập kho')]")
    CANCEL_DIALOG_BTN   = (By.XPATH,
                           "//div[@role='dialog']//button[contains(text(),'Hủy')]")

    # ── Actions ───────────────────────────────────
    def open_imports_page(self) -> "ImportsPage":
        """Mở trang nhập kho."""
        self.open(URLS["imports"])
        self.is_element_present(*self.PAGE_HEADING, timeout=10)
        return self

    def search_by_phieu(self, keyword: str) -> "ImportsPage":
        """Tìm kiếm theo mã phiếu."""
        self.type_text(*self.SEARCH_PHIEU, keyword)
        time.sleep(0.7)
        return self

    def search_by_thietbi(self, keyword: str) -> "ImportsPage":
        """Tìm kiếm theo thiết bị / nhà cung cấp."""
        self.type_text(*self.SEARCH_THIETBI, keyword)
        time.sleep(0.7)
        return self

    def clear_search_phieu(self) -> "ImportsPage":
        el = self.find_visible(*self.SEARCH_PHIEU)
        el.clear()
        time.sleep(0.5)
        return self

    def click_create_button(self) -> "ImportsPage":
        """Mở dialog tạo phiếu nhập kho."""
        self.click(*self.CREATE_BTN)
        self.is_element_present(*self.CREATE_DIALOG, timeout=8)
        return self

    def close_create_dialog(self) -> "ImportsPage":
        """Đóng dialog tạo phiếu."""
        if self.is_element_visible(*self.CANCEL_DIALOG_BTN, timeout=3):
            self.click(*self.CANCEL_DIALOG_BTN)
        return self

    def expand_first_phieu(self) -> "ImportsPage":
        """Mở rộng (expand) phiếu nhập kho đầu tiên."""
        rows = self.find_all(By.XPATH,
                             "//div[contains(@class,'cursor-pointer') and "
                             ".//span[contains(@class,'font-mono')]]")
        if rows:
            self.js_scroll_to(rows[0])
            rows[0].click()
            time.sleep(0.5)
        return self

    def click_approve_on_first_pending(self) -> "ImportsPage":
        """Duyệt phiếu đầu tiên có trạng thái 'Chờ duyệt'."""
        # Mở rộng phiếu rồi nhấn Duyệt
        self.expand_first_phieu()
        if self.is_element_visible(*self.APPROVE_BTN, timeout=5):
            self.click(*self.APPROVE_BTN)
            time.sleep(1)
        return self

    def click_reject_on_first_pending(self, reason: str = "Kiểm tra tự động") -> "ImportsPage":
        """Từ chối phiếu đầu tiên có trạng thái 'Chờ duyệt'."""
        self.expand_first_phieu()
        if self.is_element_visible(*self.REJECT_BTN, timeout=5):
            self.click(*self.REJECT_BTN)
            time.sleep(0.5)
            self.type_text(*self.REJECT_REASON_INPUT, reason)
            self.click(*self.CONFIRM_REJECT_BTN)
            time.sleep(1)
        return self

    # ── Verifications ─────────────────────────────
    def is_on_imports_page(self) -> bool:
        return "imports" in self.get_current_url()

    def get_phieu_count(self) -> int:
        """Đếm số phiếu nhập kho hiện tại trong danh sách."""
        try:
            cards = self.find_all(*self.PHIEU_CARDS)
            return len(cards)
        except Exception:
            return 0

    def has_pending_phieu(self) -> bool:
        """Kiểm tra có phiếu nào đang 'Chờ duyệt' không."""
        return self.is_element_present(*self.STATUS_CHO_DUYET, timeout=5)

    def has_approved_phieu(self) -> bool:
        return self.is_element_present(*self.STATUS_DA_DUYET, timeout=5)

    def has_rejected_phieu(self) -> bool:
        return self.is_element_present(*self.STATUS_TU_CHOI, timeout=5)

    def is_create_dialog_open(self) -> bool:
        return self.is_element_visible(*self.CREATE_DIALOG, timeout=5)

    def is_approve_button_visible(self) -> bool:
        return self.is_element_visible(*self.APPROVE_BTN, timeout=5)

    def is_reject_button_visible(self) -> bool:
        return self.is_element_visible(*self.REJECT_BTN, timeout=5)

    def is_empty_message_visible(self) -> bool:
        """Kiểm tra thông báo 'Chưa có lịch sử nhập kho'."""
        return self.is_element_present(
            By.XPATH,
            "//*[contains(text(),'Chưa có lịch sử') or contains(text(),'Chưa có dữ liệu')]",
            timeout=5
        )
