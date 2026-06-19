# -*- coding: utf-8 -*-
"""
FLOW 4 – NHẬP KHO (Imports)
════════════════════════════════════════════════════════════════
Group: TC-IMP
Mô tả: Kiểm thử luồng xem, tìm kiếm, duyệt/từ chối phiếu nhập kho.
"""
import pytest
from pages.imports_page import ImportsPage
from pages.dashboard_page import DashboardPage


@pytest.mark.flow_imports
class TestImportsFlow:
    """Bộ kiểm thử cho luồng Nhập kho."""

    # ──────────────────────────────────────────────
    #  Load & Hiển thị
    # ──────────────────────────────────────────────
    @pytest.mark.positive
    @pytest.mark.smoke
    def test_TC_IMP_001_page_loads_successfully(self, logged_in_admin):
        """
        TC-IMP-001: Trang Nhập kho tải thành công.
        Kết quả: URL chứa '/imports', tiêu đề 'Nhập kho' hiển thị.
        """
        page = ImportsPage(logged_in_admin)
        page.open_imports_page()
        assert page.is_on_imports_page(), "URL phải chứa '/imports'."
        assert page.is_element_present(*ImportsPage.PAGE_HEADING, timeout=8), \
            "Tiêu đề trang Nhập kho phải hiển thị."

    @pytest.mark.positive
    def test_TC_IMP_002_create_button_visible_for_admin(self, logged_in_admin):
        """
        TC-IMP-002: Nút 'Tạo phiếu nhập hàng' hiển thị với ADMIN.
        Kết quả: Nút tạo phiếu có thể thấy.
        """
        page = ImportsPage(logged_in_admin)
        page.open_imports_page()
        assert page.is_element_visible(*ImportsPage.CREATE_BTN, timeout=5), \
            "ADMIN phải thấy nút 'Tạo phiếu nhập hàng'."

    @pytest.mark.positive
    def test_TC_IMP_003_create_button_visible_for_warehouse(self, logged_in_warehouse):
        """
        TC-IMP-003: Nút 'Tạo phiếu nhập hàng' hiển thị với NV_KHO.
        Kết quả: NV_KHO cũng có quyền tạo phiếu.
        """
        page = ImportsPage(logged_in_warehouse)
        page.open_imports_page()
        assert page.is_element_visible(*ImportsPage.CREATE_BTN, timeout=5), \
            "NV_KHO phải thấy nút 'Tạo phiếu nhập hàng'."

    # ──────────────────────────────────────────────
    #  Dialog tạo phiếu
    # ──────────────────────────────────────────────
    @pytest.mark.positive
    def test_TC_IMP_004_open_create_dialog(self, logged_in_admin):
        """
        TC-IMP-004: Nhấn 'Tạo phiếu nhập hàng' mở dialog.
        Kết quả: Dialog xuất hiện với tiêu đề 'Tạo phiếu nhập kho thiết bị'.
        """
        page = ImportsPage(logged_in_admin)
        page.open_imports_page()
        page.click_create_button()
        assert page.is_create_dialog_open(), \
            "Dialog tạo phiếu nhập phải mở sau khi nhấn nút."

    @pytest.mark.positive
    def test_TC_IMP_005_close_create_dialog(self, logged_in_admin):
        """
        TC-IMP-005: Đóng dialog tạo phiếu bằng nút Hủy.
        Kết quả: Dialog đóng, trang nhập kho vẫn hiển thị.
        """
        page = ImportsPage(logged_in_admin)
        page.open_imports_page()
        page.click_create_button()
        page.close_create_dialog()
        assert not page.is_create_dialog_open(), \
            "Dialog phải đóng sau khi nhấn Hủy."
        assert page.is_on_imports_page(), \
            "Phải ở lại trang Nhập kho sau khi đóng dialog."

    # ──────────────────────────────────────────────
    #  Tìm kiếm
    # ──────────────────────────────────────────────
    @pytest.mark.positive
    def test_TC_IMP_006_search_by_phieu_code(self, logged_in_admin):
        """
        TC-IMP-006: Tìm kiếm theo mã phiếu 'NK-' lọc đúng kết quả.
        Kết quả: Kết quả hiển thị hoặc rỗng nếu không có dữ liệu.
        """
        page = ImportsPage(logged_in_admin)
        page.open_imports_page()
        page.search_by_phieu("NK-")
        # Không cần có dữ liệu – chỉ kiểm tra không bị lỗi UI
        assert page.is_on_imports_page(), \
            "Trang Nhập kho phải vẫn hiển thị sau khi tìm kiếm."

    @pytest.mark.negative
    def test_TC_IMP_007_search_no_result(self, logged_in_admin):
        """
        TC-IMP-007: Tìm kiếm mã phiếu không tồn tại.
        Kết quả: Hiển thị thông báo 'Chưa có lịch sử' hoặc danh sách rỗng.
        """
        page = ImportsPage(logged_in_admin)
        page.open_imports_page()
        page.search_by_phieu("NK-XXXXXXXXXX")
        assert page.is_empty_message_visible() or page.get_phieu_count() == 0, \
            "Phải hiển thị thông báo rỗng khi không tìm thấy mã phiếu."

    @pytest.mark.positive
    def test_TC_IMP_008_search_by_equipment(self, logged_in_admin):
        """
        TC-IMP-008: Tìm kiếm theo thiết bị.
        Kết quả: Kết quả tìm kiếm không gây lỗi UI.
        """
        page = ImportsPage(logged_in_admin)
        page.open_imports_page()
        page.search_by_thietbi("Máy")
        assert page.is_on_imports_page(), \
            "Trang phải vẫn hiển thị sau khi tìm kiếm theo thiết bị."

    # ──────────────────────────────────────────────
    #  Duyệt phiếu (khi có dữ liệu)
    # ──────────────────────────────────────────────
    @pytest.mark.positive
    def test_TC_IMP_009_expand_first_phieu(self, logged_in_admin):
        """
        TC-IMP-009: Expand phiếu nhập đầu tiên để xem chi tiết.
        Kết quả: Chi tiết phiếu xuất hiện (bảng thiết bị hoặc nút duyệt).
        """
        page = ImportsPage(logged_in_admin)
        page.open_imports_page()
        count = page.get_phieu_count()
        if count > 0:
            page.expand_first_phieu()
            # Sau khi expand, phải thấy bảng thiết bị hoặc nút action
            has_detail = (
                page.is_element_present(
                    *ImportsPage.APPROVE_BTN, timeout=4) or
                page.is_element_present(
                    *ImportsPage.DELETE_BTN, timeout=4)
            )
            assert has_detail, \
                "Sau khi expand, phải hiển thị chi tiết phiếu (nút duyệt/xóa)."
        else:
            pytest.skip("Không có phiếu nhập kho để kiểm thử expand.")

    @pytest.mark.positive
    def test_TC_IMP_010_approve_btn_visible_for_approver(self, logged_in_admin):
        """
        TC-IMP-010: ADMIN/QL_KHO thấy nút 'Duyệt nhập kho' khi phiếu CHO_DUYET.
        Kết quả: Nút duyệt hiển thị (nếu có phiếu đang chờ).
        """
        page = ImportsPage(logged_in_admin)
        page.open_imports_page()
        if page.has_pending_phieu():
            page.expand_first_phieu()
            assert page.is_approve_button_visible(), \
                "ADMIN phải thấy nút 'Duyệt nhập kho' cho phiếu đang chờ."
        else:
            pytest.skip("Không có phiếu 'Chờ duyệt' để kiểm thử.")

    # ──────────────────────────────────────────────
    #  Điều hướng từ Dashboard
    # ──────────────────────────────────────────────
    @pytest.mark.positive
    def test_TC_IMP_011_navigate_from_sidebar(self, logged_in_admin):
        """
        TC-IMP-011: Điều hướng đến Nhập kho từ sidebar.
        Kết quả: URL chuyển đến '/imports'.
        """
        dashboard = DashboardPage(logged_in_admin)
        dashboard.open_dashboard()
        dashboard.go_to_imports()
        page = ImportsPage(logged_in_admin)
        assert page.is_on_imports_page(), \
            "Nhấp sidebar 'Nhập kho' phải chuyển đến /imports."

    @pytest.mark.positive
    def test_TC_IMP_012_status_badges_displayed(self, logged_in_admin):
        """
        TC-IMP-012: Các badge trạng thái phiếu nhập phải hiển thị đúng.
        Kết quả: Ít nhất một badge trạng thái xuất hiện trên trang.
        """
        page = ImportsPage(logged_in_admin)
        page.open_imports_page()
        count = page.get_phieu_count()
        if count > 0:
            has_badge = (
                page.has_pending_phieu() or
                page.has_approved_phieu() or
                page.has_rejected_phieu()
            )
            assert has_badge, \
                "Phải hiển thị ít nhất một badge trạng thái phiếu nhập kho."
        else:
            pytest.skip("Không có dữ liệu phiếu nhập để kiểm thử badge.")
