# -*- coding: utf-8 -*-
"""
FLOW 2 – ĐĂNG KÝ (Register)
════════════════════════════════════════════════════════════════
Group: TC-REG
Mô tả: Kiểm thử luồng đăng ký tài khoản (các vai trò, validation).
"""
import pytest
from pages.register_page import RegisterPage
from utils.helpers import random_email, random_phone


@pytest.mark.flow_register
class TestRegisterFlow:
    """Bộ kiểm thử cho luồng Đăng ký tài khoản."""

    VALID_NAME     = "Nguyễn Thị Hồng Mai"
    VALID_PHONE    = "0327263512"
    VALID_PASSWORD = "@Mai1234567"

    # ──────────────────────────────────────────────
    #  Happy Path
    # ──────────────────────────────────────────────
    @pytest.mark.positive
    @pytest.mark.smoke
    def test_TC_REG_001_register_ql_khoa(self, driver):
        """
        TC-REG-001: Đăng ký thành công vai trò Quản lý Khoa.
        Kết quả: Hiển thị thông báo đăng ký thành công.
        """
        page = RegisterPage(driver)
        page.open_register_page()
        page.fill_and_submit(
            full_name=self.VALID_NAME,
            email=random_email("qlkhoa"),
            phone=self.VALID_PHONE,
            role="Quản lý Khoa",
            department="",
            password=self.VALID_PASSWORD,
            confirm_password=self.VALID_PASSWORD,
        )
        assert page.is_success(), \
            "Phải hiển thị thông báo đăng ký thành công cho vai trò Quản lý Khoa."

    @pytest.mark.positive
    def test_TC_REG_002_register_nv_kho(self, driver):
        """
        TC-REG-002: Đăng ký thành công vai trò Nhân viên Kho.
        Kết quả: Hiển thị thông báo đăng ký thành công.
        """
        page = RegisterPage(driver)
        page.open_register_page()
        page.fill_and_submit(
            full_name=self.VALID_NAME,
            email=random_email("nvkho"),
            phone=self.VALID_PHONE,
            role="Nhân viên Kho",
            department="",
            password=self.VALID_PASSWORD,
            confirm_password=self.VALID_PASSWORD,
        )
        assert page.is_success(), \
            "Phải hiển thị thông báo đăng ký thành công cho vai trò Nhân viên Kho."

    @pytest.mark.positive
    def test_TC_REG_003_register_truong_khoa(self, driver):
        """
        TC-REG-003: Đăng ký thành công vai trò Trưởng Khoa (có chọn khoa).
        Kết quả: Hiển thị thông báo đăng ký thành công.
        """
        page = RegisterPage(driver)
        page.open_register_page()
        page.fill_and_submit(
            full_name=self.VALID_NAME,
            email=random_email("trkhoa"),
            phone=self.VALID_PHONE,
            role="Trưởng Khoa",
            department="Khoa Nội",
            password=self.VALID_PASSWORD,
            confirm_password=self.VALID_PASSWORD,
        )
        assert page.is_success(), \
            "Phải đăng ký thành công khi chọn đầy đủ vai trò Trưởng Khoa và khoa."

    # ──────────────────────────────────────────────
    #  Negative – Họ và tên
    # ──────────────────────────────────────────────
    @pytest.mark.negative
    @pytest.mark.boundary
    def test_TC_REG_004_name_too_short(self, driver):
        """
        TC-REG-004: Họ tên chỉ có 1 ký tự (dưới biên min = 3).
        Kết quả: Hiển thị lỗi validation.
        """
        page = RegisterPage(driver)
        page.open_register_page()
        page.fill_and_submit(
            full_name="M",
            email=random_email("test"),
            phone=self.VALID_PHONE,
            role="Trưởng Khoa",
            department="Khoa Nội",
            password=self.VALID_PASSWORD,
            confirm_password=self.VALID_PASSWORD,
        )
        assert page.has_error() or page.is_still_on_register_page(), \
            "Phải báo lỗi khi họ tên quá ngắn."

    @pytest.mark.negative
    def test_TC_REG_005_name_with_numbers(self, driver):
        """
        TC-REG-005: Họ tên chứa chữ số.
        Kết quả: Hiển thị lỗi 'không được chứa số'.
        """
        page = RegisterPage(driver)
        page.open_register_page()
        page.fill_and_submit(
            full_name="Nguyễn Văn An123",
            email=random_email("test"),
            phone=self.VALID_PHONE,
            role="Trưởng Khoa",
            department="Khoa Nội",
            password=self.VALID_PASSWORD,
            confirm_password=self.VALID_PASSWORD,
        )
        assert page.has_error() or page.is_still_on_register_page(), \
            "Phải báo lỗi khi họ tên chứa chữ số."

    # ──────────────────────────────────────────────
    #  Negative – Email
    # ──────────────────────────────────────────────
    @pytest.mark.negative
    def test_TC_REG_006_email_missing_at_sign(self, driver):
        """
        TC-REG-006: Email thiếu ký tự '@'.
        Kết quả: Trình duyệt chặn submit (HTML5 validation).
        """
        page = RegisterPage(driver)
        page.open_register_page()
        page.fill_and_submit(
            full_name=self.VALID_NAME,
            email="emailsaibenhvien.vn",
            phone=self.VALID_PHONE,
            role="Trưởng Khoa",
            department="Khoa Nội",
            password=self.VALID_PASSWORD,
            confirm_password=self.VALID_PASSWORD,
        )
        assert page.is_still_on_register_page(), \
            "Phải ở lại trang đăng ký khi email thiếu @."

    @pytest.mark.negative
    def test_TC_REG_007_email_missing_domain(self, driver):
        """
        TC-REG-007: Email thiếu tên miền (abc@benhvien).
        Kết quả: Hiển thị lỗi định dạng email.
        """
        page = RegisterPage(driver)
        page.open_register_page()
        page.fill_and_submit(
            full_name=self.VALID_NAME,
            email="mai.abc@benhvien",
            phone=self.VALID_PHONE,
            role="Trưởng Khoa",
            department="Khoa Nội",
            password=self.VALID_PASSWORD,
            confirm_password=self.VALID_PASSWORD,
        )
        assert page.has_error() or page.is_still_on_register_page(), \
            "Phải báo lỗi khi email thiếu tên miền hợp lệ."

    # ──────────────────────────────────────────────
    #  Negative – Mật khẩu
    # ──────────────────────────────────────────────
    @pytest.mark.negative
    def test_TC_REG_008_password_mismatch(self, driver):
        """
        TC-REG-008: Mật khẩu và xác nhận mật khẩu không khớp.
        Kết quả: Hiển thị lỗi 'không khớp'.
        """
        page = RegisterPage(driver)
        page.open_register_page()
        page.fill_and_submit(
            full_name=self.VALID_NAME,
            email=random_email("test"),
            phone=self.VALID_PHONE,
            role="Trưởng Khoa",
            department="Khoa Nội",
            password=self.VALID_PASSWORD,
            confirm_password="@Mai000000",
        )
        assert page.has_error(), \
            "Phải báo lỗi khi mật khẩu xác nhận không khớp."

    @pytest.mark.negative
    def test_TC_REG_009_password_no_uppercase(self, driver):
        """
        TC-REG-009: Mật khẩu thiếu chữ hoa.
        Kết quả: Hiển thị lỗi yêu cầu chữ hoa.
        """
        page = RegisterPage(driver)
        page.open_register_page()
        page.fill_and_submit(
            full_name=self.VALID_NAME,
            email=random_email("test"),
            phone=self.VALID_PHONE,
            role="Trưởng Khoa",
            department="Khoa Nội",
            password="b123456789",
            confirm_password="b123456789",
        )
        assert page.has_error() or page.is_still_on_register_page(), \
            "Phải báo lỗi khi mật khẩu không có chữ hoa."

    @pytest.mark.negative
    def test_TC_REG_010_password_no_number(self, driver):
        """
        TC-REG-010: Mật khẩu thiếu chữ số.
        Kết quả: Hiển thị lỗi yêu cầu chữ số.
        """
        page = RegisterPage(driver)
        page.open_register_page()
        page.fill_and_submit(
            full_name=self.VALID_NAME,
            email=random_email("test"),
            phone=self.VALID_PHONE,
            role="Trưởng Khoa",
            department="Khoa Nội",
            password="Maimaimai@",
            confirm_password="Maimaimai@",
        )
        assert page.has_error() or page.is_still_on_register_page(), \
            "Phải báo lỗi khi mật khẩu không có chữ số."

    # ──────────────────────────────────────────────
    #  Negative – Form trống
    # ──────────────────────────────────────────────
    @pytest.mark.negative
    def test_TC_REG_011_blank_form_submit(self, driver):
        """
        TC-REG-011: Submit form hoàn toàn trống.
        Kết quả: Trình duyệt chặn submit, ở lại trang đăng ký.
        """
        page = RegisterPage(driver)
        page.open_register_page()
        page.click_submit()
        assert page.is_still_on_register_page(), \
            "Phải ở lại trang đăng ký khi form trống."

    # ──────────────────────────────────────────────
    #  Điều hướng
    # ──────────────────────────────────────────────
    @pytest.mark.positive
    def test_TC_REG_012_navigate_to_login(self, driver):
        """
        TC-REG-012: Nhấp link 'Đăng nhập' từ trang đăng ký.
        Kết quả: Chuyển hướng về trang /login.
        """
        page = RegisterPage(driver)
        page.open_register_page()
        page.click_login_link()
        assert "login" in driver.current_url, \
            "Phải chuyển hướng sang trang /login."
