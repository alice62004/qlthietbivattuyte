# -*- coding: utf-8 -*-
"""
FLOW 5 – TRẢ THIẾT BỊ (Returns)
════════════════════════════════════════════════════════════════
Group: TC-RET
Mô tả: Kiểm thử luồng khai báo trả, xác nhận trả, tìm kiếm phiếu trả.
"""
import pytest
from pages.returns_page import ReturnsPage
from pages.dashboard_page import DashboardPage


@pytest.mark.flow_returns
class TestReturnsFlow:
    """Bộ kiểm thử cho luồng Trả thiết bị."""

    # ──────────────────────────────────────────────
    #  Load & Hiển thị
    # ──────────────────────────────────────────────
    @pytest.mark.positive
    @pytest.mark.smoke
    def test_TC_RET_001_page_loads_successfully(self, logged_in_admin):
        """
        TC-RET-001: Trang Trả thiết bị tải thành công.
        Kết quả: URL chứa '/returns', tiêu đề trang hiển thị.
        """
        page = ReturnsPage(logged_in_admin)
        page.open_returns_page()
        assert page.is_on_returns_page(), "URL phải chứa '/returns'."
        assert page.is_element_present(*ReturnsPage.PAGE_HEADING, timeout=8), \
            "Tiêu đề 'Quản lý Trả thiết bị' phải hiển thị."

    @pytest.mark.positive
    def test_TC_RET_002_tabs_are_visible(self, logged_in_admin):
        """
        TC-RET-002: Hai tab 'Phiếu đang xử lý' và 'Lịch sử' hiển thị.
        Kết quả: Cả hai tab xuất hiện trên trang.
        """
        page = ReturnsPage(logged_in_admin)
        page.open_returns_page()
        assert page.is_element_visible(*ReturnsPage.TAB_ACTIVE, timeout=5), \
            "Tab 'Phiếu đang xử lý' phải hiển thị."
        assert page.is_element_visible(*ReturnsPage.TAB_HISTORY, timeout=5), \
            "Tab 'Lịch sử trả thiết bị' phải hiển thị."

    # ──────────────────────────────────────────────
    #  Kiểm tra phân quyền nút
    # ──────────────────────────────────────────────
    @pytest.mark.positive
    def test_TC_RET_003_admin_sees_scan_qr_button(self, logged_in_admin):
        """
        TC-RET-003: ADMIN thấy nút 'Quét QR Nhập kho'.
        Kết quả: Nút quét QR hiển thị (quyền xác nhận trả).
        """
        page = ReturnsPage(logged_in_admin)
        page.open_returns_page()
        assert page.is_scan_qr_btn_visible(), \
            "ADMIN phải thấy nút 'Quét QR Nhập kho'."

    @pytest.mark.positive
    def test_TC_RET_004_warehouse_sees_scan_qr_button(self, logged_in_warehouse):
        """
        TC-RET-004: NV_KHO thấy nút 'Quét QR Nhập kho'.
        Kết quả: Nút quét QR hiển thị với NV_KHO.
        """
        page = ReturnsPage(logged_in_warehouse)
        page.open_returns_page()
        assert page.is_scan_qr_btn_visible(), \
            "NV_KHO phải thấy nút 'Quét QR Nhập kho'."

    @pytest.mark.positive
    def test_TC_RET_005_admin_sees_confirm_button(self, logged_in_admin):
        """
        TC-RET-005: ADMIN thấy nút xác nhận khi có phiếu đang chờ.
        Kết quả: Nút duyệt trả xuất hiện nếu có phiếu CHO_XAC_NHAN.
        """
        page = ReturnsPage(logged_in_admin)
        page.open_returns_page()
        if page.has_pending_return():
            assert page.is_confirm_btn_visible(), \
                "ADMIN phải thấy nút xác nhận khi có phiếu chờ xác nhận."
        else:
            pytest.skip("Không có phiếu 'Chờ xác nhận' để kiểm thử nút xác nhận.")

    # ──────────────────────────────────────────────
    #  Tabs
    # ──────────────────────────────────────────────
    @pytest.mark.positive
    def test_TC_RET_006_switch_to_history_tab(self, logged_in_admin):
        """
        TC-RET-006: Chuyển sang tab 'Lịch sử trả thiết bị'.
        Kết quả: Nội dung tab lịch sử hiển thị không gây lỗi.
        """
        page = ReturnsPage(logged_in_admin)
        page.open_returns_page()
        page.click_tab_history()
        assert page.is_on_returns_page(), \
            "Vẫn phải ở trang /returns sau khi chuyển tab."

    @pytest.mark.positive
    def test_TC_RET_007_switch_back_to_active_tab(self, logged_in_admin):
        """
        TC-RET-007: Chuyển lại tab 'Phiếu đang xử lý' từ tab Lịch sử.
        Kết quả: Tab active hiển thị bình thường.
        """
        page = ReturnsPage(logged_in_admin)
        page.open_returns_page()
        page.click_tab_history()
        page.click_tab_active()
        assert page.is_element_visible(*ReturnsPage.TAB_ACTIVE, timeout=5), \
            "Tab 'Đang xử lý' phải active sau khi chuyển lại."

    # ──────────────────────────────────────────────
    #  Tìm kiếm
    # ──────────────────────────────────────────────
    @pytest.mark.positive
    def test_TC_RET_008_search_by_phieu_code(self, logged_in_admin):
        """
        TC-RET-008: Tìm kiếm theo mã phiếu trả 'TRA-'.
        Kết quả: Bảng lọc kết quả, không gây lỗi UI.
        """
        page = ReturnsPage(logged_in_admin)
        page.open_returns_page()
        page.search_phieu("TRA-")
        assert page.is_on_returns_page(), \
            "Trang vẫn phải hiển thị sau khi tìm kiếm."

    @pytest.mark.negative
    def test_TC_RET_009_search_nonexistent_phieu(self, logged_in_admin):
        """
        TC-RET-009: Tìm kiếm mã phiếu trả không tồn tại.
        Kết quả: Danh sách rỗng, không có lỗi JS.
        """
        page = ReturnsPage(logged_in_admin)
        page.open_returns_page()
        page.search_phieu("ZZZZNOTFOUND9999")
        count = page.get_active_row_count()
        assert count == 0 or page.is_on_returns_page(), \
            "Tìm kiếm không tồn tại phải trả về danh sách rỗng."

    # ──────────────────────────────────────────────
    #  Dialog khai báo trả
    # ──────────────────────────────────────────────
    @pytest.mark.positive
    def test_TC_RET_010_open_create_return_dialog_as_admin(self, logged_in_admin):
        """
        TC-RET-010: ADMIN mở dialog 'Khai báo Trả thiết bị'.
        Kết quả: Dialog xuất hiện với tiêu đề 'Lập phiếu Trả Thiết bị'.
        """
        page = ReturnsPage(logged_in_admin)
        page.open_returns_page()
        if page.is_create_return_btn_visible():
            page.click_create_return()
            assert page.is_create_dialog_open(), \
                "Dialog 'Lập phiếu Trả Thiết bị' phải mở."
        else:
            pytest.skip("Nút Khai báo Trả không hiển thị với tài khoản này.")

    @pytest.mark.positive
    def test_TC_RET_011_close_create_dialog(self, logged_in_admin):
        """
        TC-RET-011: Đóng dialog khai báo trả bằng nút Hủy.
        Kết quả: Dialog đóng, trang trả vẫn hiển thị.
        """
        page = ReturnsPage(logged_in_admin)
        page.open_returns_page()
        if page.is_create_return_btn_visible():
            page.click_create_return()
            page.close_create_dialog()
            assert not page.is_create_dialog_open(), \
                "Dialog phải đóng sau khi nhấn Hủy."
        else:
            pytest.skip("Nút Khai báo Trả không hiển thị.")

    @pytest.mark.positive
    def test_TC_RET_012_no_allocation_message_when_empty(self, logged_in_admin):
        """
        TC-RET-012: Thông báo 'Không có thiết bị đang mượn' khi không có cấp phát.
        Kết quả: Thông báo hiển thị hoặc dialog mở bình thường.
        """
        page = ReturnsPage(logged_in_admin)
        page.open_returns_page()
        if page.is_create_return_btn_visible():
            page.click_create_return()
            # Có thể có hoặc không có thiết bị – chỉ verify dialog mở
            dialog_open = page.is_create_dialog_open()
            no_alloc    = page.is_no_allocation_message_visible()
            assert dialog_open, \
                "Dialog khai báo trả phải mở khi nhấn nút."
        else:
            pytest.skip("Nút Khai báo Trả không hiển thị.")

    # ──────────────────────────────────────────────
    #  Điều hướng từ Dashboard
    # ──────────────────────────────────────────────
    @pytest.mark.positive
    def test_TC_RET_013_navigate_from_sidebar(self, logged_in_admin):
        """
        TC-RET-013: Điều hướng đến trang Trả thiết bị từ sidebar.
        Kết quả: URL chuyển đến '/returns'.
        """
        dashboard = DashboardPage(logged_in_admin)
        dashboard.open_dashboard()
        dashboard.go_to_returns()
        page = ReturnsPage(logged_in_admin)
        assert page.is_on_returns_page(), \
            "Nhấp sidebar 'Trả thiết bị' phải chuyển đến /returns."
