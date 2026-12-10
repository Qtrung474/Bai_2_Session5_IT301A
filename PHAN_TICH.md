# Phân tích và thiết kế: tiết kiệm tích lũy Techcombank

## 1. Input / Output

| Chức năng | Dữ liệu nhập (kiểu) | Kết quả in ra khi hợp lệ | Thông báo trong các bẫy |
|---|---|---|---|
| 1 | Tiền gửi (str -> int), lãi suất %/năm (str -> int điểm cơ bản) | Đã lưu: gửi <tiền>, lãi <lãi suất>%/năm. | Lỗi: Số tiền phải là số nguyên từ 1.000.000 đến 10.000.000.000 / Lỗi: Lãi suất phải từ 0 đến 20 (%/năm), tối đa 2 chữ số thập phân (dữ liệu đã lưu giữ nguyên) |
| 2 | Số tháng (str -> int, từ 1 đến 600) | Sau <n> tháng: <số dư> | Chưa nhập chức năng 1 in: Chưa nhập tiền gửi và lãi suất (chức năng 1).; số tháng sai in: Lỗi: Số tháng phải là số nguyên từ 1 đến 600 |
| 3 | Số tiền mục tiêu (str -> int) | Cần <k> tháng để đạt <tiền>. (mục tiêu <= tiền gửi trả 0 tháng) | Chưa nhập chức năng 1 in: Chưa nhập tiền gửi và lãi suất (chức năng 1).; tiền sai in lỗi parse_money; lãi tháng bằng 0 in: Lỗi: Số dư không tăng, không bao giờ đạt mục tiêu; quá 600 tháng in: Lỗi: Cần hơn 600 tháng để đạt mục tiêu |
| 4 | Số năm (str -> int, từ 1 đến 50) | Từng dòng: Năm <i>: <số dư> | Chưa nhập chức năng 1 in: Chưa nhập tiền gửi và lãi suất (chức năng 1).; số năm sai in: Lỗi: Số năm phải là số nguyên từ 1 đến 50 |
| Menu | Lựa chọn 1-5 (str) | Chạy đúng chức năng; chọn 5 in Cảm ơn quý khách đã sử dụng dịch vụ Techcombank! rồi dừng | Nhập sai (chữ, số ngoài 1-5, để trống...) in: Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5. rồi hỏi lại |

## 2. Luồng chương trình

1. Khởi tạo biến principal = None và rate_bp = None (chưa có dữ liệu gửi).
2. Lặp vô hạn (while True):
   - In menu chính 1-5 và đọc lựa chọn của người dùng.
   - Chọn 1: nhập tiền gửi và lãi suất, kiểm tra bằng parse_money() và parse_rate(). Nếu hợp lệ thì cập nhật principal, rate_bp và in xác nhận; nếu sai thì in "Lỗi: <thông báo>".
   - Chọn 2, 3, 4: kiểm tra nếu principal là None thì báo "Chưa nhập tiền gửi và lãi suất (chức năng 1)." rồi quay lại menu.
     - Chọn 2: đọc số tháng (1-600) bằng read_count(), tính bằng balance_after() và in kết quả.
     - Chọn 3: đọc mục tiêu bằng parse_money(), tính bằng months_to_reach() và in số tháng cần thiết.
     - Chọn 4: đọc số năm (1-50) bằng read_count(), lấy danh sách từ yearly_table() và in từng năm.
     - Nếu có ValueError thì bắt lỗi và in "Lỗi: <thông báo>".
   - Chọn 5: in lời cảm ơn rồi break để thoát.
   - Nhập khác 1-5: báo lựa chọn không hợp lệ rồi quay lại menu.

## 3. Ba hàm đệ quy

| Hàm | Trường hợp cơ sở | Bước đệ quy | Vì sao dừng |
|---|---|---|---|
| balance_after | months == 0 trả về principal | Tính lãi tháng = principal * rate_bp // 120000, gọi balance_after(principal + lãi tháng, rate_bp, months - 1) | Mỗi lần gọi tham số months giảm đi 1 (từ số nguyên không âm), nên chắc chắn giảm về 0 kể cả khi lãi bằng 0 |
| months_to_reach | principal >= target trả về months; months >= 600 báo ValueError; lãi tháng == 0 báo ValueError | Cộng lãi tháng vào principal và gọi months_to_reach(principal + lãi tháng, rate_bp, target, months + 1) | Nếu lãi tháng bằng 0 thì báo lỗi dừng ngay lập tức; nếu lãi dương thì months tăng 1 mỗi tầng và principal tăng dần nên chắc chắn hoặc đạt target, hoặc chạm mốc 600 rồi dừng |
| yearly_table | years == 0 trả về [] | Tính số dư cuối năm bằng balance_after(principal, rate_bp, 12), trả về [số dư cuối năm] + yearly_table(số dư cuối năm, rate_bp, years - 1) | Mỗi lần gọi tham số years giảm đi 1 nên chắc chắn về 0 (mỗi lần gọi balance_after với 12 tháng cũng chắc chắn dừng sau 12 bước) |

## 4. Độ sâu đệ quy và giới hạn 600 tháng

Hàm months_to_reach cần tối đa 601 tầng gọi (ứng với months chạy từ 0 đến 600; khi chạm months == 600 mà số dư vẫn nhỏ hơn mục tiêu thì hàm báo lỗi ValueError và dừng ngay).

Giới hạn 600 tháng giúp tránh lỗi RecursionError vì giới hạn độ sâu đệ quy mặc định của Python (sys.getrecursionlimit()) chỉ vào khoảng 1.000 tầng. Khi khống chế ở mức tối đa 600 tháng (601 tầng), số khung trên call stack luôn nhỏ hơn ngưỡng 1.000 của Python nên không bị tràn ngăn xếp. Đồng thời nhờ kiểm tra lãi một tháng bằng 0 ở mỗi bước nên trường hợp số dư không tăng cũng dừng ngay từ tầng đầu tiên.
