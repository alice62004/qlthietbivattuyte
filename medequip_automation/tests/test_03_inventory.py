# -*- coding: utf-8 -*-
"""
FLOW 3 – TỒN KHO (Inventory)
════════════════════════════════════════════════════════════════
Group: TC-INV
Mô tả: Kiểm thử luồng xem và tìm kiếm danh sách tồn kho.
"""
import pytest
from pages.inventory_page import InventoryPage
from pages.dashboard_page import DashboardPage


@pytest.mark.flow_inventory
class TestInventoryFlow:
    """Bộ kiểm thử cho luồng Tồn kho."""

    # ──────────────────────────────────────────────
    #  Load & Hiển thị
    # ──────────────────────────────────────────────
    @pytest.mark.positive
    @pytest.mark.smoke
    def test_TC_INV_001_page_loads_successfully(self, logged_in_admin):
        """
        TC-INV-001: Trang Tồn kho tải thành công sau khi đăng nhập.
        Kết quả: URL chứa '/inventory', tiêu đề trang hiển thị.
        """
        page = InventoryPage(logged_in_admin)
        page.open_inventory_page()
        assert page.is_on_inventory_page(), \
            "URL phải chứa '/inventory'."
        assert page.is_element_present(*InventoryPage.PAGE_HEADING, timeout=8), \
            "Tiêu đề trang Tồn kho phải hiển thị."

    @pytest.mark.positive
    def test_TC_INV_002_table_has_data(self, logged_in_admin):
        """
        TC-INV-002: Bảng tồn kho hiển thị dữ liệu (có ít nhất 1 hàng).
        Kết quả: Số hàng > 0 hoặc có dữ liệu hiển thị.
        """
        page = InventoryPage(logged_in_admin)
        page.open_inventory_page()
        row_count = page.get_row_count()
        assert row_count > 0 or not page.is_table_empty(), \
            f"Bảng tồn kho phải có dữ liệu. Số hàng hiện tại: {row_count}."

    @pytest.mark.positive
    def test_TC_INV_003_column_headers_visible(self, logged_in_admin):
        """
        TC-INV-003: Các cột tiêu đề bảng phải hiển thị đúng.
        Kết quả: Có ít nhất 2 cột tiêu đề hiển thị.
        """
        page = InventoryPage(logged_in_admin)
        page.open_inventory_page()
        headers = page.get_column_headers()
        assert len(headers) >= 2, \
            f"Bảng phải có ít nhất 2 cột tiêu đề. Tìm thấy: {headers}."

    # ──────────────────────────────────────────────
    #  Tìm kiếm
    # ──────────────────────────────────────────────
    @pytest.mark.positive
    def test_TC_INV_004_search_by_keyword_found(self, logged_in_admin):
        """
        TC-INV-004: Tìm kiếm với từ khóa hợp lệ trả về kết quả.
        Kết quả: Bảng lọc ra kết quả tương ứng (không rỗng).
        """
        page = InventoryPage(logged_in_admin)
        page.open_inventory_page()
        initial_count = page.get_row_count()

        # Lấy text hàng đầu để tìm kiếm lại
        first_text = page.get_first_row_text()
        keyword = first_text.split()[0] if first_text else "a"
        page.search(keyword)

        after_count = page.get_row_count()
        assert not page.is_table_empty(), \
            f"Tìm kiếm '{keyword}' phải trả về ít nhất 1 kết quả."

    @pytest.mark.negative
    def test_TC_INV_005_search_no_result(self, logged_in_admin):
        """
        TC-INV-005: Tìm kiếm từ khóa không tồn tại trả về rỗng.
        Kết quả: Bảng rỗng hoặc hiển thị thông báo 'Không có'.
        """
        page = InventoryPage(logged_in_admin)
        page.open_inventory_page()
        page.search("ZZZZZ_KHONG_TON_TAI_9999")
        assert page.is_table_empty(), \
            "Tìm kiếm với từ khóa không tồn tại phải trả về bảng rỗng."

    @pytest.mark.positive
    def test_TC_INV_006_clear_search_restores_table(self, logged_in_admin):
        """
        TC-INV-006: Xóa từ khóa tìm kiếm khôi phục toàn bộ danh sách.
        Kết quả: Số hàng sau khi xóa >= số hàng khi tìm kiếm.
        """
        page = InventoryPage(logged_in_admin)
        page.open_inventory_page()
        initial_count = page.get_row_count()
        page.search("xyz_test")
        page.clear_search()
        restored_count = page.get_row_count()
        assert restored_count >= initial_count or not page.is_table_empty(), \
            "Sau khi xóa tìm kiếm, danh sách phải được khôi phục."

    # ──────────────────────────────────────────────
    #  Điều hướng từ Dashboard
    # ──────────────────────────────────────────────
    @pytest.mark.positive
    def test_TC_INV_007_navigate_from_sidebar(self, logged_in_admin):
        """
        TC-INV-007: Điều hướng đến trang Tồn kho từ sidebar.
        Kết quả: URL chuyển đến '/inventory'.
        """
        dashboard = DashboardPage(logged_in_admin)
        dashboard.open_dashboard()
        dashboard.go_to_inventory()
        page = InventoryPage(logged_in_admin)
        assert page.is_on_inventory_page(), \
            "Nhấp sidebar 'Tồn kho' phải chuyển đến /inventory."

    # ──────────────────────────────────────────────
    #  Chi tiết thiết bị
    # ──────────────────────────────────────────────
    @pytest.mark.positive
    def test_TC_INV_008_click_row_opens_detail(self, logged_in_admin):
        """
        TC-INV-008: Nhấp vào hàng đầu tiên mở dialog chi tiết thiết bị.
        Kết quả: Dialog chi tiết xuất hiện.
        """
        page = InventoryPage(logged_in_admin)
        page.open_inventory_page()
        if page.get_row_count() > 0:
            page.click_first_row()
            assert page.is_detail_dialog_open(), \
                "Nhấp vào hàng phải mở dialog chi tiết thiết bị."
        else:
            pytest.skip("Không có dữ liệu tồn kho để kiểm thử chi tiết.")

    @pytest.mark.positive
    def test_TC_INV_009_close_detail_dialog(self, logged_in_admin):
        """
        TC-INV-009: Đóng dialog chi tiết thiết bị.
        Kết quả: Dialog đóng, bảng danh sách vẫn hiển thị.
        """
        page = InventoryPage(logged_in_admin)
        page.open_inventory_page()
        if page.get_row_count() > 0:
            page.click_first_row()
            if page.is_detail_dialog_open():
                page.close_dialog()
                assert not page.is_detail_dialog_open(), \
                    "Dialog phải đóng sau khi nhấn nút đóng."
        else:
            pytest.skip("Không có dữ liệu để kiểm thử đóng dialog.")

    # ──────────────────────────────────────────────
    #  Quyền truy cập
    # ──────────────────────────────────────────────
    @pytest.mark.positive
    def test_TC_INV_010_warehouse_staff_can_view(self, logged_in_warehouse):
        """
        TC-INV-010: Nhân viên kho có thể xem trang Tồn kho.
        Kết quả: Trang tải thành công, không bị chặn quyền.
        """
        page = InventoryPage(logged_in_warehouse)
        page.open_inventory_page()
        assert page.is_on_inventory_page(), \
            "NV_KHO phải có quyền xem trang Tồn kho."
