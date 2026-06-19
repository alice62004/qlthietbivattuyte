# -*- coding: utf-8 -*-
"""
ReturnsPage – Page Object cho trang Trả thiết bị (/returns)
"""
import time
from selenium.webdriver.common.by import By
from pages.base_page import BasePage
from utils.config import URLS


class ReturnsPage(BasePage):
    """
    Page Object đại diện cho trang /returns của MedEquip.
    Hỗ trợ: xem phiếu trả, khai báo trả, xác nhận trả, quét QR.
    """

    # ── Locators – Header ─────────────────────────
    PAGE_HEADING        = (By.XPATH,
                           "//*[contains(text(),'Trả thiết bị') or "
                           "contains(text(),'Quản lý Trả')]")
    CREATE_RETURN_BTN   = (By.XPATH,
                           "//button[contains(., 'Khai báo Trả') or "
                           "contains(., 'Tạo phiếu trả')]")
    SCAN_QR_BTN         = (By.XPATH,
                           "//button[contains(., 'Quét QR') or contains(., 'QR Nhập kho')]")

    # ── Locators – Tabs ───────────────────────────
    TAB_ACTIVE          = (By.XPATH,
                           "//button[@role='tab' and (contains(., 'đang xử lý') or "
                           "contains(., 'Đang xử lý'))]")
    TAB_HISTORY         = (By.XPATH,
                           "//button[@role='tab' and contains(., 'Lịch sử')]")

    # ── Locators – Search ─────────────────────────
    SEARCH_INPUT        = (By.XPATH,
                           "//input[@placeholder and contains(@placeholder,'mã phiếu')]")

    # ── Locators – Table (Active returns) ─────────
    ACTIVE_ROWS         = (By.CSS_SELECTOR,
                           "[role='tabpanel']:not([hidden]) tbody tr")
    FIRST_ACTIVE_ROW    = (By.XPATH,
                           "(//*[@role='tabpanel' and not(@hidden)]//tbody//tr)[1]")

    # Status badges
    STATUS_CHO_XAC_NHAN = (By.XPATH, "//*[contains(text(),'Chờ xác nhận')]")
    STATUS_DA_TRA       = (By.XPATH, "//*[contains(text(),'Đã nhập kho')]")
    STATUS_HUY          = (By.XPATH, "//*[contains(text(),'Đã hủy')]")

    # ── Locators – Action buttons per row ─────────
    CONFIRM_ROW_BTN     = (By.XPATH,
                           "//button[@title='Duyệt' or contains(@class,'text-success')]")
    QR_CODE_BTN         = (By.XPATH,
                           "//button[@title='Mã QR']")
    DELETE_ROW_BTN      = (By.XPATH,
                           "//button[@title='Xóa' and contains(@class,'text-destructive')]")

    # ── Locators – Create Return Dialog ──────────
    CREATE_DIALOG       = (By.XPATH,
                           "//div[@role='dialog']//h2[contains(., 'Lập phiếu Trả')]")
    NO_ALLOC_MSG        = (By.XPATH,
                           "//div[@role='dialog']//*[contains(text(),'Không có thiết bị')]")
    SUBMIT_RETURN_BTN   = (By.XPATH,
                           "//div[@role='dialog']//button[contains(., 'Tạo Phiếu Trả')]")
    CANCEL_DIALOG_BTN   = (By.XPATH,
                           "//div[@role='dialog']//button[contains(text(),'Hủy')]")

    # ── Locators – Confirm Dialog ─────────────────
    CONFIRM_DIALOG      = (By.XPATH,
                           "//div[@role='dialog']//h2[contains(., 'Xác nhận')]")
    CONFIRM_OK_BTN      = (By.XPATH,
                           "//div[@role='dialog']//button[contains(., 'Xác nhận nhập kho')]")
    CONFIRM_REJECT_BTN  = (By.XPATH,
                           "//div[@role='dialog']//button[contains(., 'Từ chối')]")

    # ── Locators – QR Dialog ──────────────────────
    QR_DIALOG           = (By.XPATH,
                           "//div[@role='dialog']//*[contains(@class,'qr') or "
                           "contains(@class,'QR') or contains(., 'QR')]")

    # ── Actions ───────────────────────────────────
    def open_returns_page(self) -> "ReturnsPage":
        """Mở trang trả thiết bị."""
        self.open(URLS["returns"])
        self.is_element_present(*self.PAGE_HEADING, timeout=10)
        return self

    def click_tab_active(self) -> "ReturnsPage":
        """Chuyển sang tab 'Phiếu đang xử lý'."""
        self.click(*self.TAB_ACTIVE)
        time.sleep(0.4)
        return self

    def click_tab_history(self) -> "ReturnsPage":
        """Chuyển sang tab 'Lịch sử trả thiết bị'."""
        self.click(*self.TAB_HISTORY)
        time.sleep(0.4)
        return self

    def search_phieu(self, keyword: str) -> "ReturnsPage":
        """Tìm kiếm theo mã phiếu trả."""
        self.type_text(*self.SEARCH_INPUT, keyword)
        time.sleep(0.7)
        return self

    def click_create_return(self) -> "ReturnsPage":
        """Mở dialog Khai báo Trả thiết bị."""
        self.click(*self.CREATE_RETURN_BTN)
        self.is_element_present(*self.CREATE_DIALOG, timeout=8)
        return self

    def close_create_dialog(self) -> "ReturnsPage":
        """Đóng dialog tạo phiếu trả."""
        if self.is_element_visible(*self.CANCEL_DIALOG_BTN, timeout=3):
            self.click(*self.CANCEL_DIALOG_BTN)
        return self

    def click_confirm_first_return(self) -> "ReturnsPage":
        """Xác nhận phiếu trả đầu tiên trong danh sách."""
        btns = self.find_all(*self.CONFIRM_ROW_BTN)
        if btns:
            self.js_scroll_to(btns[0])
            btns[0].click()
            time.sleep(0.5)
        return self

    def confirm_return_in_dialog(self, approve: bool = True) -> "ReturnsPage":
        """Xác nhận hoặc từ chối trong dialog xác nhận trả."""
        if self.is_element_visible(*self.CONFIRM_DIALOG, timeout=5):
            if approve:
                self.click(*self.CONFIRM_OK_BTN)
            else:
                self.click(*self.CONFIRM_REJECT_BTN)
            time.sleep(1)
        return self

    def click_scan_qr(self) -> "ReturnsPage":
        """Mở modal quét QR."""
        self.click(*self.SCAN_QR_BTN)
        return self

    def click_qr_of_first_row(self) -> "ReturnsPage":
        """Nhấp vào nút xem QR của hàng đầu tiên."""
        btns = self.find_all(*self.QR_CODE_BTN)
        if btns:
            btns[0].click()
            time.sleep(0.5)
        return self

    # ── Verifications ─────────────────────────────
    def is_on_returns_page(self) -> bool:
        return "returns" in self.get_current_url()

    def get_active_row_count(self) -> int:
        try:
            rows = self.find_all(*self.ACTIVE_ROWS)
            return len(rows)
        except Exception:
            return 0

    def has_pending_return(self) -> bool:
        return self.is_element_present(*self.STATUS_CHO_XAC_NHAN, timeout=5)

    def has_confirmed_return(self) -> bool:
        return self.is_element_present(*self.STATUS_DA_TRA, timeout=5)

    def is_create_dialog_open(self) -> bool:
        return self.is_element_visible(*self.CREATE_DIALOG, timeout=5)

    def is_no_allocation_message_visible(self) -> bool:
        """Kiểm tra thông báo 'Không có thiết bị đang mượn'."""
        return self.is_element_visible(*self.NO_ALLOC_MSG, timeout=5)

    def is_qr_dialog_visible(self) -> bool:
        return self.is_element_visible(*self.QR_DIALOG, timeout=5)

    def is_create_return_btn_visible(self) -> bool:
        """Kiểm tra nút 'Khai báo Trả' có hiển thị (quyền TRUONG_KHOA)."""
        return self.is_element_visible(*self.CREATE_RETURN_BTN, timeout=5)

    def is_scan_qr_btn_visible(self) -> bool:
        """Kiểm tra nút 'Quét QR' có hiển thị (quyền NV_KHO)."""
        return self.is_element_visible(*self.SCAN_QR_BTN, timeout=5)

    def is_confirm_btn_visible(self) -> bool:
        """Kiểm tra có nút duyệt trả không (quyền NV_KHO/ADMIN)."""
        return self.is_element_present(*self.CONFIRM_ROW_BTN, timeout=5)
