*** Settings ***
Library           SeleniumLibrary
Library           String
Suite Setup       Open Browser To Register Page
Suite Teardown    Close All Browsers
Test Setup        Go To Register Page
Test Teardown     Clear Session And Form

*** Variables ***
${URL}            http://localhost:8080/register
${BROWSER}        chrome
${HOTEN_INPUT}    id=hoTen
${EMAIL_INPUT}    id=email
${PHONE_INPUT}    id=soDienThoai
${ROLE_TRIGGER}   xpath=//label[contains(text(),'Vai trò mong muốn')]/following-sibling::button
${DEPT_TRIGGER}   xpath=//label[contains(text(),'Khoa phụ trách')]/following-sibling::button
${PASS_INPUT}     id=password
${CONFIRM_PASS}   id=confirmPassword
${SUBMIT_BTN}     css=button[type='submit']

*** Keywords ***
Open Browser To Register Page
    [Documentation]    Khởi tạo trình duyệt Chrome và đi tới trang đăng ký
    Open Browser    ${URL}    ${BROWSER}
    Maximize Browser Window
    Set Selenium Speed    0.2 seconds

Go To Register Page
    [Documentation]    Đi tới trang đăng ký và đảm bảo trang được load sạch
    Go To    ${URL}
    # Chờ cho đến khi thông báo thành công ở test trước đó hoàn toàn biến mất (nếu có)
    Wait Until Page Does Not Contain Element    xpath=//p[contains(@class, 'text-green-600')]    5s
    Wait Until Page Contains Element    ${HOTEN_INPUT}    10s

Clear Session And Form
    [Documentation]    Xóa cookies và bộ nhớ session/localStorage để các test case độc lập
    Delete All Cookies
    Execute Javascript    window.localStorage.clear();
    Execute Javascript    window.sessionStorage.clear();

Generate Random Email
    [Documentation]    Tạo email ngẫu nhiên để tránh lỗi trùng lặp khi chạy test nhiều lần
    [Arguments]    ${prefix}
    ${rand}=    Generate Random String    8    [NUMBERS][LETTERS]
    ${email}=    Set Variable    ${prefix}_${rand}@benhvien.vn
    RETURN    ${email}

Fill And Submit Registration Form
    [Documentation]    Nhập dữ liệu vào form đăng ký và bấm Submit
    [Arguments]    ${hoTen}    ${email}    ${soDienThoai}    ${vaiTro}    ${khoa}    ${password}    ${confirmPassword}
    
    # Họ và tên
    Clear Element Text    ${HOTEN_INPUT}
    Run Keyword If    '${hoTen}' != '${EMPTY}'    Input Text    ${HOTEN_INPUT}    ${hoTen}
    
    # Email
    Clear Element Text    ${EMAIL_INPUT}
    Run Keyword If    '${email}' != '${EMPTY}'    Input Text    ${EMAIL_INPUT}    ${email}
    
    # Số điện thoại
    Clear Element Text    ${PHONE_INPUT}
    Run Keyword If    '${soDienThoai}' != '${EMPTY}'    Input Text    ${PHONE_INPUT}    ${soDienThoai}
    
    # Chọn vai trò mong muốn (Shadcn Select Trigger)
    Click Element    ${ROLE_TRIGGER}
    Wait Until Page Contains Element    xpath=//div[@role='option'][contains(., '${vaiTro}')]    5s
    Click Element    xpath=//div[@role='option'][contains(., '${vaiTro}')]
    Sleep    0.3s
    
    # Chọn khoa phụ trách nếu vai trò là Trưởng Khoa và tên khoa được truyền vào
    IF    '${vaiTro}' == 'Trưởng Khoa' and '${khoa}' != '${EMPTY}'
        Click Element    ${DEPT_TRIGGER}
        Wait Until Page Contains Element    xpath=//div[@role='option'][contains(., '${khoa}')]    5s
        Click Element    xpath=//div[@role='option'][contains(., '${khoa}')]
        Sleep    0.3s
    END
    
    # Mật khẩu
    Clear Element Text    ${PASS_INPUT}
    Run Keyword If    '${password}' != '${EMPTY}'    Input Text    ${PASS_INPUT}    ${password}
    
    # Xác nhận mật khẩu
    Clear Element Text    ${CONFIRM_PASS}
    Run Keyword If    '${confirmPassword}' != '${EMPTY}'    Input Text    ${CONFIRM_PASS}    ${confirmPassword}
    
    # Bấm đăng ký
    Click Button    ${SUBMIT_BTN}
    Sleep    1.5s

Verify Success Message
    [Documentation]    Xác thực thông báo đăng ký thành công
    Wait Until Page Contains Element    xpath=//p[contains(@class, 'text-green-600')]    8s
    Element Should Contain    xpath=//p[contains(@class, 'text-green-600')]    Đăng ký thành công

Verify Error Message
    [Documentation]    Xác thực thông báo lỗi màu đỏ của hệ thống
    [Arguments]    ${expectedError}
    Wait Until Page Contains Element    xpath=//div[contains(@class, 'text-destructive')]//p    8s
    Element Should Contain    xpath=//div[contains(@class, 'text-destructive')]//p    ${expectedError}

Verify Browser Blocked Submit
    [Documentation]    Xác thực xem trình duyệt có chặn gửi form không (vẫn ở nguyên URL /register)
    Location Should Be    ${URL}

*** Test Cases ***
TC-REG-001: Đăng ký thành công vai trò Quản lý khoa (Happy Path)
    [Tags]    HappyPath    Positive
    ${email}=    Generate Random Email    mai_qlkhoa
    Fill And Submit Registration Form    Nguyễn Thị Hồng Mai    ${email}    0327263512    Quản lý Khoa    ${EMPTY}    @Mai1234567    @Mai1234567
    Verify Success Message

TC-REG-002: Đăng ký thành công vai trò Nhân viên kho
    [Tags]    HappyPath    Positive
    ${email}=    Generate Random Email    mai_nvkho
    Fill And Submit Registration Form    Nguyễn Thị Hồng Mai    ${email}    0327263512    Nhân viên Kho    ${EMPTY}    @Mai1234567    @Mai1234567
    Verify Success Message

TC-REG-003: Đăng ký thành công vai trò Trưởng Khoa
    [Tags]    HappyPath    Positive
    ${email}=    Generate Random Email    mai_trkhoa
    Fill And Submit Registration Form    Nguyễn Thị Hồng Mai    ${email}    0327263512    Trưởng Khoa    Khoa Nội    @Mai1234567    @Mai1234567
    Verify Success Message

TC-REG-004: Kiểm tra bắt lỗi khi Họ và tên chỉ có 1 ký tự (Dưới biên Min)
    [Tags]    Negative    Boundary
    ${email}=    Generate Random Email    mai_test
    Fill And Submit Registration Form    M    ${email}    0327263512    Trưởng Khoa    Khoa Nội    @Mai1234567    @Mai1234567
    Verify Error Message    Họ và tên phải có ít nhất 3 ký tự

TC-REG-005: Kiểm tra bắt lỗi khi Họ và tên có 51 ký tự (Vượt biên Max)
    [Tags]    Negative    Boundary
    ${email}=    Generate Random Email    mai_test
    ${long_name}=    Set Variable    Aaaaaaaaaa Bbbbbbbbbb Cccccccccc Dddddddddd Eeeeeeeeee F
    Fill And Submit Registration Form    ${long_name}    ${email}    0327263512    Trưởng Khoa    Khoa Nội    @Mai1234567    @Mai1234567
    Verify Error Message    tên quá dài

TC-REG-006: Nhập Email sai định dạng (Thiếu ký tự "@")
    [Tags]    Negative    Email
    ${rand}=    Generate Random String    6    [NUMBERS][LETTERS]
    Fill And Submit Registration Form    Nguyễn Thị Hồng Mai    mai123_${rand}_benhvien.vn    0327263512    Trưởng Khoa    Khoa Nội    @Mai1234567    @Mai1234567
    Verify Browser Blocked Submit

TC-REG-007: Kiểm tra bắt lỗi khi Email thiếu phần tên miền
    [Tags]    Negative    Email
    ${rand}=    Generate Random String    6    [NUMBERS][LETTERS]
    Fill And Submit Registration Form    Nguyễn Thị Hồng Mai    mai.123.234_${rand}@benhvien    0327263512    Trưởng Khoa    Khoa Nội    @Mai1234567    @Mai1234567
    Verify Error Message    Định dạng email không hợp lệ

TC-REG-008: Họ và tên chứa chữ số
    [Tags]    Negative    Name
    ${email}=    Generate Random Email    mai_test
    Fill And Submit Registration Form    Nguyễn Thị Hồng Mai12345    ${email}    0327263512    Trưởng Khoa    Khoa Nội    @Mai1234567    @Mai1234567
    Verify Error Message    Họ và tên không được chứa số

TC-REG-009: Họ tên chứa ký tự đặc biệt
    [Tags]    Negative    Name
    ${email}=    Generate Random Email    mai_test
    Fill And Submit Registration Form    dvdfew456564644@@@    ${email}    0327263512    Trưởng Khoa    Khoa Nội    @Mai1234567    @Mai1234567
    Verify Error Message    Tên không được chứa ký tự đặc biệt

TC-REG-010: Kiểm tra lỗi Số điện thoại không được nhập chữ
    [Tags]    Negative    Phone
    ${email}=    Generate Random Email    mai_test
    Fill And Submit Registration Form    Nguyễn Thị Hồng Mai    ${email}    01234567gghg89    Trưởng Khoa    Khoa Nội    @Mai1234567    @Mai1234567
    Verify Error Message    Số điện thoại không được nhập chữ

TC-REG-011: Email định dạng có dấu chấm hợp lệ
    [Tags]    Positive    Email
    ${rand}=    Generate Random String    6    [NUMBERS]
    ${email}=    Set Variable    mai.123.234.${rand}@benhvien.vn
    Fill And Submit Registration Form    Nguyễn Thị Hồng Mai    ${email}    0327263512    Trưởng Khoa    Khoa Nội    @Mai1234567    @Mai1234567
    Verify Success Message

TC-REG-012: Email có dấu chấm ngay trước ký tự @ (Không hợp lệ)
    [Tags]    Negative    Email
    ${rand}=    Generate Random String    6    [NUMBERS][LETTERS]
    Fill And Submit Registration Form    Nguyễn Thị Hồng Mai    mai.123.234.${rand}.@benhvien.vn    0327263512    Trưởng Khoa    Khoa Nội    @Mai1234567    @Mai1234567
    Verify Error Message    Định dạng email không hợp lệ

TC-REG-013: Email có dấu hai chấm liên tiếp (..)
    [Tags]    Negative    Email
    ${rand}=    Generate Random String    6    [NUMBERS][LETTERS]
    Fill And Submit Registration Form    Nguyễn Thị Hồng Mai    abbott..${rand}@ab.com    0327263512    Trưởng Khoa    Khoa Nội    @Mai1234567    @Mai1234567
    Verify Error Message    email không đúng định dạng

TC-REG-014: Mật khẩu mạnh đầy đủ định dạng (Đăng ký thành công)
    [Tags]    Positive    Password
    ${email}=    Generate Random Email    mai_pwstrong
    Fill And Submit Registration Form    Nguyễn Thị Hồng Mai    ${email}    0327263512    Trưởng Khoa    Khoa Nội    @Mai1234567    @Mai1234567
    Verify Success Message

TC-REG-015: Kiểm tra logic so sánh: Xác nhận mật khẩu không khớp
    [Tags]    Negative    Password
    ${email}=    Generate Random Email    mai_test
    Fill And Submit Registration Form    Nguyễn Thị Hồng Mai    ${email}    0327263512    Trưởng Khoa    Khoa Nội    @Mai1234567    @Mai1234
    Verify Error Message    Mật khẩu và xác nhận mật khẩu không khớp

TC-REG-016: Mật khẩu thiếu chữ hoa
    [Tags]    Negative    Password
    ${email}=    Generate Random Email    mai_test
    Fill And Submit Registration Form    Nguyễn Thị Hồng Mai    ${email}    0327263512    Trưởng Khoa    Khoa Nội    b123456789    b123456789
    Verify Error Message    Mật khẩu phải có ít nhất 1 chữ hoa

TC-REG-017: Mật khẩu thiếu chữ thường
    [Tags]    Negative    Password
    ${email}=    Generate Random Email    mai_test
    Fill And Submit Registration Form    Nguyễn Thị Hồng Mai    ${email}    0327263512    Trưởng Khoa    Khoa Nội    M123456789    M123456789
    Verify Error Message    Mật khẩu phải có ít nhất 1 chữ thường

TC-REG-018: Mật khẩu có 21 ký tự (Vượt biên Max)
    [Tags]    Negative    Password
    ${email}=    Generate Random Email    mai_test
    Fill And Submit Registration Form    Nguyễn Thị Hồng Mai    ${email}    0327263512    Trưởng Khoa    Khoa Nội    @Mai1234567890123456789012    @Mai1234567890123456789012
    Verify Error Message    mật khẩu quá dài

TC-REG-019: Mật khẩu thiếu chữ số
    [Tags]    Negative    Password
    ${email}=    Generate Random Email    mai_test
    Fill And Submit Registration Form    Nguyễn Thị Hồng Mai    ${email}    0327263512    Trưởng Khoa    Khoa Nội    Maimaimai    Maimaimai
    Verify Error Message    Mật khẩu phải có ít nhất 1 chữ số

TC-REG-020: Kiểm tra hành vi Submit khi toàn bộ form trống (Blank Form)
    [Tags]    Negative    Blank
    Fill And Submit Registration Form    ${EMPTY}    ${EMPTY}    ${EMPTY}    Trưởng Khoa    Khoa Nội    ${EMPTY}    ${EMPTY}
    Verify Browser Blocked Submit
