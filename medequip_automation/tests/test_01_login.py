# -*- coding: utf-8 -*-
"""
FLOW 1 – ĐĂNG NHẬP (Login)
════════════════════════════════════════════════════════════════
Group: TC-LOGIN
Mô tả: Kiểm thử toàn bộ luồng đăng nhập của MedEquip.
Bao gồm: happy path, sai thông tin, bỏ trống, phân quyền, đăng xuất.
"""
import pytest
from pages.login_page import LoginPage
from pages.dashboard_page import DashboardPage
from utils.config import CREDENTIALS, URLS


@pytest.mark.flow_login
class TestLoginFlow:
    """Bộ kiểm thử cho luồng Đăng nhập."""

    # ──────────────────────────────────────────────
    #  Happy Path
    # ──────────────────────────────────────────────
    @pytest.mark.positive
    @pytest.mark.smoke
    def test_TC_LOGIN_001_login_success_admin(self, driver):
        """
        TC-LOGIN-001: Đăng nhập thành công với tài khoản ADMIN.
        Kết quả mong đợi: Chuyển hướng về Dashboard, sidebar hiển thị.
        """
        login_page = LoginPage(driver)
        login_page.open_login_page()
        login_page.login(
            CREDENTIALS["admin"]["email"],
            CREDENTIALS["admin"]["password"]
        )
        dashboard = DashboardPage(driver)
        assert dashboard.is_on_dashboard(), \
            "Phải chuyển hướng về Dashboard sau khi đăng nhập ADMIN thành công."
        assert dashboard.is_sidebar_visible(), \
            "Sidebar phải hiển thị sau khi đăng nhập thành công."

    @pytest.mark.positive
    def test_TC_LOGIN_002_login_success_warehouse(self, driver):
        """
        TC-LOGIN-002: Đăng nhập thành công với tài khoản Nhân viên kho (NV_KHO).
        Kết quả mong đợi: Chuyển hướng về Dashboard.
        """
        login_page = LoginPage(driver)
        login_page.open_login_page()
        login_page.login(
            CREDENTIALS["warehouse"]["email"],
            CREDENTIALS["warehouse"]["password"]
        )
        dashboard = DashboardPage(driver)
        assert dashboard.is_on_dashboard(), \
            "NV_KHO phải được chuyển hướng về Dashboard sau khi đăng nhập."

    @pytest.mark.positive
    def test_TC_LOGIN_003_login_success_manager(self, driver):
        """
        TC-LOGIN-003: Đăng nhập thành công với tài khoản Quản lý kho (QL_KHO).
        Kết quả mong đợi: Chuyển hướng về Dashboard.
        """
        login_page = LoginPage(driver)
        login_page.open_login_page()
        login_page.login(
            CREDENTIALS["manager"]["email"],
            CREDENTIALS["manager"]["password"]
        )
        dashboard = DashboardPage(driver)
        assert dashboard.is_on_dashboard(), \
            "QL_KHO phải được chuyển hướng về Dashboard sau khi đăng nhập."

    # ──────────────────────────────────────────────
    #  Negative – Sai thông tin
    # ──────────────────────────────────────────────
    @pytest.mark.negative
    def test_TC_LOGIN_004_wrong_password(self, driver):
        """
        TC-LOGIN-004: Nhập đúng email nhưng sai mật khẩu.
        Kết quả mong đợi: Hiển thị thông báo lỗi, KHÔNG chuyển hướng.
        """
        login_page = LoginPage(driver)
        login_page.open_login_page()
        login_page.login(CREDENTIALS["admin"]["email"], "SaiMatKhau999")
        assert login_page.is_login_page() or login_page.has_error(), \
            "Phải hiển thị lỗi khi nhập sai mật khẩu."

    @pytest.mark.negative
    def test_TC_LOGIN_005_wrong_email(self, driver):
        """
        TC-LOGIN-005: Nhập email không tồn tại trong hệ thống.
        Kết quả mong đợi: Hiển thị thông báo lỗi.
        """
        login_page = LoginPage(driver)
        login_page.open_login_page()
        login_page.login("khongtontai@benhvien.vn", "123456")
        assert login_page.is_login_page() or login_page.has_error(), \
            "Phải hiển thị lỗi khi email không tồn tại."

    @pytest.mark.negative
    def test_TC_LOGIN_006_wrong_email_format(self, driver):
        """
        TC-LOGIN-006: Nhập email sai định dạng (thiếu @).
        Kết quả mong đợi: Trình duyệt chặn submit hoặc hiển thị lỗi validation.
        """
        login_page = LoginPage(driver)
        login_page.open_login_page()
        login_page.enter_email("emailkhongdingdang.vn")
        login_page.enter_password("123456")
        login_page.click_submit()
        assert login_page.is_login_page(), \
            "Phải ở lại trang login khi email sai định dạng."

    @pytest.mark.negative
    def test_TC_LOGIN_007_empty_email(self, driver):
        """
        TC-LOGIN-007: Bỏ trống trường Email.
        Kết quả mong đợi: Trình duyệt chặn submit.
        """
        login_page = LoginPage(driver)
        login_page.open_login_page()
        login_page.enter_password("123456")
        login_page.click_submit()
        assert login_page.is_login_page(), \
            "Phải ở lại trang login khi bỏ trống email."

    @pytest.mark.negative
    def test_TC_LOGIN_008_empty_password(self, driver):
        """
        TC-LOGIN-008: Bỏ trống trường Mật khẩu.
        Kết quả mong đợi: Trình duyệt chặn submit hoặc hiển thị lỗi.
        """
        login_page = LoginPage(driver)
        login_page.open_login_page()
        login_page.enter_email(CREDENTIALS["admin"]["email"])
        login_page.click_submit()
        assert login_page.is_login_page(), \
            "Phải ở lại trang login khi bỏ trống mật khẩu."

    @pytest.mark.negative
    def test_TC_LOGIN_009_both_fields_empty(self, driver):
        """
        TC-LOGIN-009: Bỏ trống cả hai trường.
        Kết quả mong đợi: Trình duyệt chặn submit.
        """
        login_page = LoginPage(driver)
        login_page.open_login_page()
        login_page.click_submit()
        assert login_page.is_login_page(), \
            "Phải ở lại trang login khi form trống hoàn toàn."

    # ──────────────────────────────────────────────
    #  Điều hướng
    # ──────────────────────────────────────────────
    @pytest.mark.positive
    def test_TC_LOGIN_010_redirect_to_register(self, driver):
        """
        TC-LOGIN-010: Nhấp link 'Đăng ký' trên trang Login.
        Kết quả mong đợi: Chuyển hướng đến trang /register.
        """
        login_page = LoginPage(driver)
        login_page.open_login_page()
        login_page.click_register_link()
        assert "register" in driver.current_url, \
            "Phải chuyển hướng sang trang /register."

    @pytest.mark.positive
    @pytest.mark.regression
    def test_TC_LOGIN_011_already_logged_in_redirect(self, driver):
        """
        TC-LOGIN-011: Truy cập /login khi đã đăng nhập.
        Kết quả mong đợi: Tự động chuyển về Dashboard (không cho vào /login).
        """
        # Đăng nhập trước
        login_page = LoginPage(driver)
        login_page.open_login_page()
        login_page.login(CREDENTIALS["admin"]["email"], CREDENTIALS["admin"]["password"])
        # Thử vào lại /login
        login_page.open(URLS["login"])
        import time; time.sleep(1)
        assert "login" not in driver.current_url or \
               DashboardPage(driver).is_on_dashboard(), \
            "Khi đã đăng nhập, truy cập /login phải redirect về Dashboard."

    # ──────────────────────────────────────────────
    #  Đăng xuất
    # ──────────────────────────────────────────────
    @pytest.mark.positive
    @pytest.mark.smoke
    def test_TC_LOGIN_012_logout_success(self, logged_in_admin):
        """
        TC-LOGIN-012: Đăng xuất thành công.
        Kết quả mong đợi: Chuyển hướng về trang /login.
        """
        dashboard = DashboardPage(logged_in_admin)
        assert dashboard.is_on_dashboard(), "Phải đang ở Dashboard trước khi đăng xuất."
        dashboard.click_logout()
        import time; time.sleep(1.5)
        assert "login" in logged_in_admin.current_url, \
            "Sau khi đăng xuất phải chuyển về trang /login."
