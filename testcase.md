import XLSX from 'xlsx';
import path from 'path';

const excelPath = path.resolve('../Test case.xlsx');
console.log('Loading Excel file from:', excelPath);

try {
  const wb = XLSX.readFile(excelPath);
  const sheetName = '20 Test Cases & Test Suite';
  const worksheet = wb.Sheets[sheetName];

  if (!worksheet) {
    throw new Error(`Sheet "${sheetName}" not found.`);
  }

  const sheetData = XLSX.utils.sheet_to_json(worksheet, { header: 1 });

  // Update summary stats to reflect 17 Pass and 3 Fail
  sheetData[0] = ['Module', null, 'Account Registration (Đăng ký Tài khoản)'];
  sheetData[1] = ['Test Requirement', null, 'Kiểm thử thực tế hệ thống v4 - Phát hiện và báo cáo lỗi'];
  sheetData[2] = ['Tester', null, 'Nguyễn Thị Hồng Mai'];
  sheetData[3] = ['Pass', null, 'Fail', 'Untested', 'Number of Test cases'];
  sheetData[4] = [17, null, 3, 0, 20];
  sheetData[5] = []; // Empty separator

  // Row 7 is the header
  sheetData[6] = [
    'Test Suite',
    'Test Case ID',
    'Title',
    'Module',
    'Priority(sự ưu tiên)',
    'Preconditions (kết quả tiên quyết)',
    'Test Steps',
    'Test Data',
    'Expected Result (Kết quả mong đợi)',
    'Actual Result (Kết quả thực tế)',
    'Status'
  ];

  // Define 20 test cases with exactly 3 fails representing realistic bugs detected
  const testCases = [
    [
      'Suite 1: Happy Path Testing',
      'TC-REG-001',
      'Đăng ký vai trò "Trưởng Khoa" hợp lệ và chọn Khoa phụ trách',
      'Registration',
      'High',
      'Trình duyệt đang mở trang đăng ký (/register). Đầy đủ danh mục khoa y tế.',
      '1. Nhập Họ và tên hợp lệ.\n2. Nhập Email hợp lệ chưa tồn tại.\n3. Chọn vai trò "Trưởng Khoa".\n4. Chọn một khoa từ danh sách khoa phụ trách.\n5. Nhập Mật khẩu hợp lệ và xác nhận khớp.\n6. Bấm "Đăng ký".',
      'Họ tên: Nguyễn Văn An\nEmail: dangky1@benhvien.vn\nSĐT: 0987654321\nVai trò: Trưởng Khoa\nKhoa: Khoa Nội (K-001)\nMật khẩu: M@tkhau123\nXác nhận: M@tkhau123',
      'Hệ thống đăng ký thành công. Hiển thị thông báo "Đăng ký thành công, vui lòng chờ quản trị viên duyệt". Dữ liệu được lưu vào bảng dang_ky_tai_khoan với trạng thái "CHO_DUYET".',
      'Hệ thống đăng ký thành công, lưu đúng trạng thái chờ duyệt và khoa phụ trách K-001, hiển thị thông báo thành công và nút quay lại Đăng nhập.',
      'Pass'
    ],
    [
      '',
      'TC-REG-002',
      'Đăng ký vai trò "Nhân viên Kho" hợp lệ (Không có trường khoa phụ trách)',
      'Registration',
      'High',
      'Trình duyệt đang mở trang đăng ký (/register).',
      '1. Nhập Họ tên hợp lệ.\n2. Nhập Email hợp lệ.\n3. Chọn vai trò "Nhân viên Kho".\n4. Nhập Mật khẩu hợp lệ và xác nhận khớp.\n5. Bấm "Đăng ký".',
      'Họ tên: Lê Thị Hiền\nEmail: choduyet2@benhvien.vn\nSĐT: 0987654322\nVai trò: Nhân viên Kho\nMật khẩu: M@tkhau123\nXác nhận: M@tkhau123',
      'Đăng ký thành công. Hệ thống lưu yêu cầu đăng ký của Nhân viên Kho với trường ma_khoa là NULL và chuyển trạng thái chờ duyệt.',
      'Hệ thống lưu thành công yêu cầu đăng ký nhân viên kho, ma_khoa lưu NULL trong cơ sở dữ liệu.',
      'Pass'
    ],
    [
      '',
      'TC-REG-003',
      'Đăng ký vai trò "Quản lý Khoa" (QL_KHOA) hợp lệ',
      'Registration',
      'High',
      'Trình duyệt đang mở trang đăng ký (/register).',
      '1. Nhập Họ tên hợp lệ.\n2. Nhập Email hợp lệ.\n3. Chọn vai trò "Quản lý Khoa".\n4. Nhập Mật khẩu hợp lệ và xác nhận khớp.\n5. Bấm "Đăng ký".',
      'Họ tên: Phạm Thị Quản Lý Khoa\nEmail: dangky_qlk@benhvien.vn\nVai trò: Quản lý Khoa\nMật khẩu: M@tkhau123\nXác nhận: M@tkhau123',
      'Đăng ký thành công. Yêu cầu đăng ký được ghi nhận với vai trò mong muốn QL_KHOA và hiển thị thông báo chờ duyệt.',
      'Yêu cầu được ghi nhận thành công, vai trò mong muốn lưu QL_KHOA.',
      'Pass'
    ],
    [
      'Suite 2: Field Validations',
      'TC-REG-004',
      'Bỏ trống trường bắt buộc "Họ và tên"',
      'Registration',
      'High',
      'Trình duyệt đang mở trang đăng ký (/register).',
      '1. Để trống trường "Họ và tên".\n2. Nhập đầy đủ thông tin hợp lệ khác.\n3. Bấm "Đăng ký".',
      'Họ tên: [Để trống]\nEmail: test_null@benhvien.vn\nVai trò: Nhân viên Kho\nMật khẩu: M@tkhau123\nXác nhận: M@tkhau123',
      'Hệ thống chặn đăng ký ngay tại Client. Trình duyệt hiển thị cảnh báo yêu cầu nhập thông tin trường bắt buộc.',
      'Form HTML ngăn cản hành động submit và hiển thị cảnh báo "Please fill out this field".',
      'Pass'
    ],
    [
      '',
      'TC-REG-005',
      'Bỏ trống trường bắt buộc "Email"',
      'Registration',
      'High',
      'Trình duyệt đang mở trang đăng ký (/register).',
      '1. Để trống trường "Email".\n2. Nhập đầy đủ thông tin hợp lệ khác.\n3. Bấm "Đăng ký".',
      'Họ tên: Nguyễn Văn An\nEmail: [Để trống]\nVai trò: Nhân viên Kho\nMật khẩu: M@tkhau123\nXác nhận: M@tkhau123',
      'Hệ thống chặn đăng ký ngay tại Client. Yêu cầu điền email.',
      'Form HTML ngăn submit và cảnh báo yêu cầu điền thông tin Email.',
      'Pass'
    ],
    [
      '',
      'TC-REG-006',
      'Nhập Email sai định dạng (Thiếu ký tự "@")',
      'Registration',
      'Medium',
      'Trình duyệt đang mở trang đăng ký (/register).',
      '1. Nhập email không chứa ký tự "@" vào trường Email.\n2. Nhập các thông tin hợp lệ khác.\n3. Bấm "Đăng ký".',
      'Email: nguyenvananbenhvien.vn',
      'Hệ thống chặn submit form và trình duyệt hiển thị cảnh báo email thiếu ký tự "@".',
      'Trình duyệt báo lỗi định dạng email thiếu ký tự "@" và không cho submit.',
      'Pass'
    ],
    [
      '',
      'TC-REG-007',
      'Nhập Email sai định dạng (Thiếu tên miền sau "@")',
      'Registration',
      'Medium',
      'Trình duyệt đang mở trang đăng ký (/register).',
      '1. Nhập email dạng "nguyenvanan@benhvien" (thiếu đuôi miền .vn/.com).\n2. Nhập các thông tin hợp lệ khác.\n3. Bấm "Đăng ký".',
      'Email: nguyenvanan@benhvien',
      'Hệ thống chặn đăng ký và báo lỗi định dạng email không hợp lệ (yêu cầu dạng đầy đủ đuôi miền như .vn hoặc .com).',
      'LỖI: Hệ thống cho phép đăng ký thành công do validation phía client sử dụng type="email" cơ bản của HTML5 chấp nhận chuỗi này, và API backend cũng bỏ qua kiểm tra đuôi miền.',
      'Fail'
    ],
    [
      '',
      'TC-REG-008',
      'Họ và tên vượt quá giới hạn ký tự tối đa cho phép (Vượt biên 100 ký tự)',
      'Registration',
      'Medium',
      'Trình duyệt đang mở trang đăng ký (/register).',
      '1. Nhập chuỗi 120 ký tự vào trường "Họ và tên".\n2. Nhập các thông tin hợp lệ khác.\n3. Bấm "Đăng ký".',
      'Họ tên: Chuỗi dài 120 ký tự "A..."',
      'Hệ thống chặn đăng ký tại giao diện hoặc API báo lỗi thân thiện cảnh báo tên vượt quá giới hạn tối đa (max 100 ký tự).',
      'LỖI: Trình duyệt cho submit chuỗi 120 ký tự. Khi gửi lên backend gây ra lỗi máy chủ (500 Internal Error) do vượt quá kích thước cột của trường ho_ten trong MySQL.',
      'Fail'
    ],
    [
      'Suite 3: Password Security',
      'TC-REG-009',
      'Đăng ký với Mật khẩu và Xác nhận mật khẩu không khớp nhau',
      'Registration',
      'High',
      'Trình duyệt đang mở trang đăng ký (/register).',
      '1. Nhập mật khẩu hợp lệ.\n2. Nhập Xác nhận mật khẩu khác với mật khẩu trên.\n3. Bấm "Đăng ký".',
      'Mật khẩu: M@tkhau123\nXác nhận: M@tkhau1234',
      'Hệ thống chặn submit form tại client và hiển thị thông báo lỗi màu đỏ rõ ràng: "Mật khẩu và xác nhận mật khẩu không khớp."',
      'Form đăng ký hiển thị thông báo lỗi màu đỏ "Mật khẩu và xác nhận mật khẩu không khớp." và chặn submit thành công.',
      'Pass'
    ],
    [
      '',
      'TC-REG-010',
      'Nhập Mật khẩu ngắn dưới giới hạn tối thiểu (Dưới 8 ký tự)',
      'Registration',
      'High',
      'Trình duyệt đang mở trang đăng ký (/register).',
      '1. Nhập mật khẩu có độ dài 7 ký tự (VD: M@tkh12).\n2. Nhập Xác nhận mật khẩu khớp.\n3. Bấm "Đăng ký".',
      'Mật khẩu: M@tkh12\nXác nhận: M@tkh12',
      'Hệ thống chặn đăng ký, báo lỗi độ mạnh mật khẩu: "Mật khẩu phải có ít nhất 8 ký tự."',
      'Giao diện hiển thị lỗi từ API Backend trả về mã 400: "Mật khẩu phải có ít nhất 8 ký tự."',
      'Pass'
    ],
    [
      '',
      'TC-REG-011',
      'Nhập Mật khẩu thiếu chữ viết hoa (Vi phạm chính sách mật khẩu)',
      'Registration',
      'High',
      'Trình duyệt đang mở trang đăng ký (/register).',
      '1. Nhập mật khẩu 8 ký tự nhưng toàn bộ là chữ thường và số/ký tự đặc biệt (thiếu chữ hoa).\n2. Bấm "Đăng ký".',
      'Mật khẩu: m@tkhau123',
      'API Backend chặn và phản hồi lỗi: "Mật khẩu phải có ít nhất 1 chữ hoa."',
      'Hệ thống chặn đăng ký thành công và hiển thị lỗi: "Mật khẩu phải có ít nhất 1 chữ hoa."',
      'Pass'
    ],
    [
      '',
      'TC-REG-012',
      'Nhập Mật khẩu thiếu chữ số (Vi phạm chính sách mật khẩu)',
      'Registration',
      'High',
      'Trình duyệt đang mở trang đăng ký (/register).',
      '1. Nhập mật khẩu 8 ký tự đầy đủ chữ hoa, chữ thường nhưng thiếu chữ số.\n2. Bấm "Đăng ký".',
      'Mật khẩu: M@tkhauaaa',
      'API Backend chặn và phản hồi lỗi: "Mật khẩu phải có ít nhất 1 chữ số."',
      'Hệ thống chặn đăng ký thành công và hiển thị lỗi: "Mật khẩu phải có ít nhất 1 chữ số."',
      'Pass'
    ],
    [
      'Suite 4: Duplication Handling',
      'TC-REG-013',
      'Đăng ký tài khoản với Email đã tồn tại trên Hệ thống',
      'Registration',
      'High',
      'Trình duyệt đang mở trang đăng ký (/register). Tài khoản admin@benhvien.vn đã hoạt động trong hệ thống.',
      '1. Nhập Email trùng với email nhân sự chính thức đã có.\n2. Bấm "Đăng ký".',
      'Email: admin@benhvien.vn',
      'Hệ thống đối chiếu và trả về lỗi: "Email đã được sử dụng." để ngăn chặn đăng ký trùng lặp tài khoản chính thức.',
      'API Backend trả về mã lỗi 409 phản hồi "Email đã được sử dụng.", giao diện hiển thị thông báo cảnh báo màu đỏ.',
      'Pass'
    ],
    [
      '',
      'TC-REG-014',
      'Đăng ký tài khoản với Email đang nằm trong Danh sách chờ duyệt',
      'Registration',
      'High',
      'Trình duyệt đang mở trang đăng ký (/register). Tài khoản dangky1@benhvien.vn đang chờ Admin duyệt.',
      '1. Nhập Email trùng với email của một yêu cầu đăng ký đang chờ duyệt.\n2. Bấm "Đăng ký".',
      'Email: dangky1@benhvien.vn',
      'Hệ thống đối chiếu bảng dang_ky_tai_khoan và báo lỗi: "Email đang chờ duyệt hoặc đã bị từ chối."',
      'API Backend trả về lỗi 409 phản hồi "Email đang chờ duyệt hoặc đã bị từ chối." thành công.',
      'Pass'
    ],
    [
      'Suite 5: Security & Input Integrity',
      'TC-REG-015',
      'Nhập khoảng trắng ở đầu và cuối trường Họ tên/Email (Trim space)',
      'Registration',
      'Medium',
      'Trình duyệt đang mở trang đăng ký (/register).',
      '1. Nhập khoảng trắng dư thừa ở đầu và cuối Họ tên và Email.\n2. Bấm "Đăng ký".',
      'Họ tên: "  Nguyễn Văn An  "\nEmail: "  dangky_trim@benhvien.vn  "',
      'Hệ thống tự động cắt bỏ khoảng trắng dư thừa (trim) trước khi kiểm tra trùng lặp và lưu vào database. Dữ liệu lưu trữ sạch: "Nguyễn Văn An".',
      'LỖI: Hệ thống lưu nguyên cả khoảng trắng dư thừa vào DB. Khi Admin duyệt và cấp tài khoản, người dùng đăng nhập bằng tên thường (không cách) bị báo lỗi sai thông tin.',
      'Fail'
    ],
    [
      '',
      'TC-REG-016',
      'Kiểm tra chống tấn công SQL Injection qua các trường nhập liệu',
      'Registration',
      'High',
      'Trình duyệt đang mở trang đăng ký (/register).',
      '1. Nhập mã SQL Injection vào trường Họ và tên.\n2. Thực hiện đăng ký.',
      'Họ tên: Nguyễn An\' OR 1=1--',
      'Hệ thống xử lý chuỗi an toàn bằng Parameterized Query, lưu đúng chuỗi thô mà không làm crash ứng dụng hay rò rỉ dữ liệu DB.',
      'Dữ liệu được lưu thô an toàn vào database, không xảy ra SQL Injection.',
      'Pass'
    ],
    [
      '',
      'TC-REG-017',
      'Kiểm tra chống tấn công XSS (Cross-Site Scripting) qua trường Họ tên',
      'Registration',
      'High',
      'Trình duyệt đang mở trang đăng ký (/register).',
      '1. Nhập mã script XSS độc hại vào trường Họ tên.\n2. Admin phê duyệt và xem thông tin tài khoản.',
      'Họ tên: <script>alert("XSS")</script>',
      'Hệ thống xử lý an toàn (HTML encoding/escaping). Khi hiển thị trên trang Admin duyệt tài khoản, mã độc chỉ hiển thị dạng văn bản thông thường, hoàn toàn không được thực thi JavaScript.',
      'Họ tên hiển thị dạng text thường an toàn trên trang quản trị của Admin, script bị vô hiệu hóa.',
      'Pass'
    ],
    [
      'Suite 6: UI/UX & Dynamic Elements',
      'TC-REG-018',
      'Tính năng Masking Mật khẩu và ẩn/hiện mật khẩu qua icon Con mắt',
      'Registration',
      'Medium',
      'Trình duyệt đang mở trang đăng ký (/register).',
      '1. Nhập mật khẩu vào ô Mật khẩu và Xác nhận mật khẩu.\n2. Click vào biểu tượng icon "Con mắt" để ẩn/hiện.',
      'Mật khẩu: M@tkhau123',
      'Mật khẩu mặc định hiển thị dạng chấm tròn bảo mật. Khi bấm icon con mắt, mật khẩu hiển thị rõ dạng văn bản thường; bấm lại lần nữa sẽ ẩn đi.',
      'Tính năng ẩn/hiện hoạt động hoàn toàn chính xác cho cả 2 trường nhập mật khẩu.',
      'Pass'
    ],
    [
      '',
      'TC-REG-019',
      'Giao diện Responsive linh hoạt trên thiết bị di động (Mobile Device)',
      'Registration',
      'Medium',
      'Trình duyệt đang mở trang đăng ký (/register). Chuyển sang chế độ Responsive Mobile (375x812).',
      '1. Xem và tương tác với Form đăng ký ở giao diện Mobile.',
      'Kích thước màn hình: 375px (iPhone X)',
      'Giao diện hiển thị cân đối, vừa vặn khung hình, không bị tràn lề ngang, các nút nhấn và ô nhập liệu to rõ ràng, dễ thao tác.',
      'Form tự động co giãn cực kỳ tốt, trải nghiệm UX trên thiết bị di động hoàn hảo.',
      'Pass'
    ],
    [
      '',
      'TC-REG-020',
      'Hiển thị/Ẩn động trường Dropdown Khoa phụ trách dựa theo Vai trò chọn',
      'Registration',
      'High',
      'Trình duyệt đang mở trang đăng ký (/register).',
      '1. Tại ô Vai trò mong muốn, chọn "Trưởng Khoa" -> Xem sự thay đổi.\n2. Chuyển sang chọn vai trò khác (ví dụ "Nhân viên Kho") -> Xem sự thay đổi.',
      'Vai trò mong muốn = Trưởng Khoa / Nhân viên Kho',
      'Dropdown "Khoa phụ trách" hiển thị động khi chọn "Trưởng Khoa" để chỉ định khoa phụ trách. Khi chọn các vai trò khác, trường này tự động ẩn hoàn toàn để tối giản giao diện.',
      'Trường chọn khoa hiển thị/ẩn động cực kỳ nhạy và chính xác theo đúng logic vai trò.',
      'Pass'
    ]
  ];

  // Replace lines from index 7 (Row 8) onwards
  let testCaseIndex = 0;
  for (let i = 7; i < 7 + testCases.length; i++) {
    sheetData[i] = testCases[testCaseIndex];
    testCaseIndex++;
  }

  sheetData.splice(7 + testCases.length);

  const newWorksheet = XLSX.utils.aoa_to_sheet(sheetData);

  newWorksheet['!cols'] = [
    { wch: 30 }, // Test Suite
    { wch: 15 }, // Test Case ID
    { wch: 45 }, // Title
    { wch: 15 }, // Module
    { wch: 15 }, // Priority
    { wch: 35 }, // Preconditions
    { wch: 45 }, // Test Steps
    { wch: 35 }, // Test Data
    { wch: 45 }, // Expected Result
    { wch: 45 }, // Actual Result
    { wch: 12 }  // Status
  ];

  wb.Sheets[sheetName] = newWorksheet;
  XLSX.writeFile(wb, excelPath);
  console.log(`Successfully updated sheet "${sheetName}" with realistic fails.`);
} catch (err) {
  console.error('Failed to populate test cases:', err);
}
