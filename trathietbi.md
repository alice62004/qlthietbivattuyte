Dưới đây là giải thích chi tiết về các file code và luồng hoạt động của tính năng Trả thiết bị trong dự án MedEquip của bạn.

1. Luồng hoạt động tổng quát
Trưởng khoa: Chọn các thiết bị đang mượn -> Tạo phiếu trả (Hệ thống tạo mã QR).
Nhân viên kho: Xem danh sách phiếu chờ -> Quét mã QR hoặc chọn phiếu -> Xác nhận nhập kho.
Hệ thống: Tự động cộng lại số lượng vào kho (Tồn kho), trừ số lượng đang dùng, và đánh dấu phiếu cấp phát ban đầu là "Đã trả".
2. Chi tiết các file Backend (Server)
📂 server/controllers/returnController.js (Logic nghiệp vụ)
Đây là "bộ não" xử lý mọi tính toán và cập nhật cơ sở dữ liệu.

createReturn: Khi Trưởng khoa tạo phiếu, hàm này sẽ:
Tạo mã phiếu duy nhất (ví dụ: TRA-2026-12345).
Tính toán số lượng quy đổi (nếu trả theo hộp nhưng kho quản lý theo cái).
Đánh dấu phiếu cấp phát gốc là YEU_CAU_TRA để không bị trả trùng lặp.
Gửi thông báo (sendNotification) cho toàn bộ nhân viên kho.
confirmReturn: Khi nhân viên kho duyệt phiếu:
Nếu Đồng ý (approved): Hệ thống kiểm tra tình trạng (tinhTrangKhiTra). Nếu thiết bị Tốt, nó cộng lại vào so_luong_kho. Nếu Hỏng, nó cộng vào so_luong_hu. Đồng thời trừ so_luong_dang_dung.
Nếu Từ chối: Trả trạng thái thiết bị về lại "Chưa trả" để Trưởng khoa có thể làm lại phiếu khác.
📂 server/routes/returns.js (Định tuyến API)
File này định nghĩa các "cổng" để Frontend giao tiếp với Backend.

Nó sử dụng authMiddleware để kiểm tra đăng nhập và roleMiddleware để phân quyền.
Ví dụ: Chỉ TRUONG_KHOA mới được gọi API /create, và chỉ NV_KHO mới được gọi API /confirm.
3. Chi tiết các file Frontend (Client)
📂 client/src/pages/ReturnsPage.tsx (Giao diện người dùng)
Đây là file chứa toàn bộ giao diện bạn đang mở. Nó bao gồm:

State Management: Sử dụng useState để quản lý danh sách phiếu, dữ liệu form, và trạng thái các Dialog (Hộp thoại).
QR Code: Sử dụng thư viện qrcode.react để hiển thị mã QR sau khi tạo phiếu thành công, giúp nhân viên kho quét mã nhanh chóng.
QR Scanner: Sử dụng @yudiel/react-qr-scanner để mở camera điện thoại/máy tính và quét mã QR từ phía nhân viên kho.
Xử lý ảnh: Có logic kiểm tra và bắt buộc tải ảnh minh chứng (anhMinhChung) nếu trả vật tư tiêu hao còn nguyên seal.
📂 client/src/types/index.ts (Định nghĩa kiểu dữ liệu)
Đảm bảo tính nhất quán của dữ liệu giữa Frontend và Backend.

PhieuTraThietBi: Định nghĩa cấu trúc một phiếu trả gồm: mã phiếu, ngày tạo, trạng thái, và danh sách chi tiết thiết bị.
TINH_TRANG_TRA_LABELS: Chuyển đổi các mã code như NGUYEN_SEAL, HONG thành tiếng Việt ("Nguyên seal", "Hỏng") để hiển thị lên màn hình.
4. Tóm tắt các bảng Database liên quan
phieu_tra_thiet_bi: Lưu thông tin tổng quát của lần trả đó.
chi_tiet_phieu_tra: Lưu danh sách các thiết bị cụ thể trong phiếu đó (số lượng, tình trạng).
ton_kho: Bảng này cực kỳ quan trọng, nó sẽ biến động (tăng/giảm số lượng) ngay khi nhân viên kho nhấn nút "Xác nhận".
Lời khuyên: Nếu bạn muốn thay đổi logic về việc cộng/trừ số lượng kho, hãy tập trung vào hàm confirmReturn trong file returnController.js. Nếu muốn sửa giao diện hoặc form nhập, hãy sửa trong ReturnsPage.tsx.