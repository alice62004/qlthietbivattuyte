# -*- coding: utf-8 -*-
"""
DashboardPage – Page Object cho trang Dashboard (/)
"""
from selenium.webdriver.common.by import By
from pages.base_page import BasePage
from utils.config import URLS


class DashboardPage(BasePage):
    """
    Page Object đại diện cho trang Dashboard của MedEquip.
    Kiểm tra sidebar navigation, các stat card và điều hướng nhanh.
    """

    # ── Locators – Sidebar Navigation ─────────────
    NAV_DASHBOARD   = (By.XPATH, "//nav//*[contains(text(),'Dashboard') or contains(text(),'Tổng quan')]")
    NAV_INVENTORY   = (By.XPATH, "//nav//*[contains(text(),'Tồn kho') or contains(text(),'Kho')]")
    NAV_IMPORTS     = (By.XPATH, "//nav//*[contains(text(),'Nhập kho')]")
    NAV_EXPORTS     = (By.XPATH, "//nav//*[contains(text(),'Xuất kho')]")
    NAV_REQUESTS    = (By.XPATH, "//nav//*[contains(text(),'Yêu cầu')]")
    NAV_RETURNS     = (By.XPATH, "//nav//*[contains(text(),'Trả thiết bị')]")
    NAV_USERS       = (By.XPATH, "//nav//*[contains(text(),'Người dùng')]")
    NAV_REPORTS     = (By.XPATH, "//nav//*[contains(text(),'Báo cáo')]")

    # ── Locators – Header / User area ─────────────
    USER_AVATAR     = (By.XPATH,
                       "//*[contains(@class,'avatar')] | "
                       "//*[contains(@class,'Avatar')]")
    LOGOUT_BTN      = (By.XPATH,
                       "//*[contains(text(),'Đăng xuất')] | "
                       "//*[contains(text(),'Logout')]")

    # ── Locators – Stat cards ─────────────────────
    STAT_CARDS      = (By.CSS_SELECTOR, ".card, [class*='card'], [class*='stat']")
    PAGE_HEADING    = (By.XPATH,
                       "//h1 | //h2[contains(@class,'text-2xl') or contains(@class,'text-xl')]")

    # ── Actions ───────────────────────────────────
    def open_dashboard(self) -> "DashboardPage":
        self.open(URLS["dashboard"])
        return self

    def navigate_to(self, nav_locator: tuple) -> "DashboardPage":
        """Nhấp vào mục điều hướng trong sidebar."""
        self.click(*nav_locator)
        return self

    def click_logout(self) -> None:
        """Mở menu người dùng và đăng xuất."""
        # Thử click avatar trước, sau đó tìm nút logout
        if self.is_element_visible(*self.USER_AVATAR, timeout=3):
            self.click(*self.USER_AVATAR)
        self.click(*self.LOGOUT_BTN)

    def go_to_inventory(self) -> None:
        self.click(*self.NAV_INVENTORY)

    def go_to_imports(self) -> None:
        self.click(*self.NAV_IMPORTS)

    def go_to_returns(self) -> None:
        self.click(*self.NAV_RETURNS)

    def go_to_users(self) -> None:
        self.click(*self.NAV_USERS)

    # ── Verifications ─────────────────────────────
    def is_on_dashboard(self) -> bool:
        """Kiểm tra dashboard đã load xong."""
        url_ok = "login" not in self.get_current_url()
        return url_ok and self.is_element_present(*self.PAGE_HEADING, timeout=8)

    def get_page_heading(self) -> str:
        if self.is_element_visible(*self.PAGE_HEADING, timeout=5):
            return self.get_text(*self.PAGE_HEADING)
        return ""

    def count_stat_cards(self) -> int:
        """Đếm số stat card trên dashboard."""
        try:
            cards = self.find_all(*self.STAT_CARDS)
            return len(cards)
        except Exception:
            return 0

    def is_nav_item_visible(self, nav_locator: tuple) -> bool:
        return self.is_element_visible(*nav_locator, timeout=5)

    def is_sidebar_visible(self) -> bool:
        """Kiểm tra sidebar hiển thị."""
        return self.is_element_present(*self.NAV_DASHBOARD, timeout=5)
