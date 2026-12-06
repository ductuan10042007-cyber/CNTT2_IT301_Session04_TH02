# PHÂN TÍCH J&T WAYBILL CHECK CLI

## 1. Mục tiêu

Xây dựng chương trình kiểm tra mã vận đơn J&T Express.

Mã vận đơn gồm:
- Tiền tố JT.
- 10 chữ số.
- Chữ số cuối là chữ số kiểm tra Luhn.

Các thao tác xử lý chuỗi và danh sách mã sử dụng đệ quy.

## 2. Input và Output

### Chức năng 1: Kiểm tra mã vận đơn

Input:
- Mã vận đơn.
- Hoặc 9 chữ số đầu để tạo mã mới.

Output:
- Mã hợp lệ.
- Mã sai chữ số kiểm tra.
- Mã đầy đủ khi tạo mới.

### Chức năng 2: Nhận đơn

Input:
- Mã vận đơn.
- Tên người nhận.

Điều kiện:
- Đúng định dạng.
- Đúng chữ số kiểm tra.
- Chưa được nhận.
- Người nhận không được để trống.

Output:
- Thông báo nhận đơn thành công.
- Hoặc thông báo lỗi tương ứng.

### Chức năng 3: Kiểm tra lô mã

Input:
- Danh sách mã cách nhau bởi dấu phẩy.

Output:
- Số lượng mã hợp lệ.
- Danh sách mã sai theo thứ tự ban đầu.

### Chức năng 4: Xem đơn đã nhận

Input:
- Danh sách đơn.

Output:
- Mã vận đơn.
- Người nhận.

### Chức năng 5: Thoát

Output:
Cảm ơn quý khách. Hẹn gặp lại!

## 3. Thuật toán Luhn

Bước 1:
Đi từ chữ số cuối sang trái.

Bước 2:
Gấp đôi các chữ số ở vị trí thứ 2, 4, 6...

Bước 3:
Nếu kết quả lớn hơn 9 thì trừ 9.

Bước 4:
Cộng tất cả các chữ số.

Bước 5:
Nếu tổng chia hết cho 10 thì mã hợp lệ.

## 4. Phân tích đệ quy

### Hàm clean

Trường hợp cơ sở:
- Chuỗi rỗng trả về chuỗi rỗng.

Bước đệ quy:
- Xử lý ký tự đầu.
- Bỏ dấu cách và dấu gạch ngang.
- Chuyển ký tự còn lại thành chữ hoa.
- Tiếp tục xử lý phần còn lại.

### Hàm luhn_sum

Trường hợp cơ sở:
- Chỉ số nhỏ hơn 0 trả về 0.

Bước đệ quy:
- Lấy chữ số tại vị trí hiện tại.
- Xác định có cần nhân đôi hay không.
- Cộng kết quả với lần gọi tiếp theo.

### Hàm invalid_codes

Trường hợp cơ sở:
- Danh sách rỗng trả về danh sách rỗng.

Bước đệ quy:
- Kiểm tra mã đầu tiên.
- Nếu sai thì thêm vào kết quả.
- Tiếp tục kiểm tra phần còn lại.

## 5. Điều kiện dừng

Mỗi lần gọi đệ quy đều giảm độ dài chuỗi hoặc danh sách.

Do đó, các hàm sẽ kết thúc khi chuỗi hoặc danh sách rỗng.

## 6. Các trường hợp đặc biệt

- Chuỗi rỗng.
- Mã thiếu hoặc thừa chữ số.
- Mã có ký tự không phải số.
- Mã sai chữ số kiểm tra.
- Mã đã được nhận.
- Người nhận rỗng.
- Lô mã không có mã sai.
- Menu nhập không hợp lệ.

## 7. Giới hạn đệ quy

Với lô mã rất lớn, Python có thể gặp RecursionError do giới hạn độ sâu đệ quy.

Không nên dùng đệ quy cho danh sách có hàng nghìn phần tử trong ứng dụng thực tế.

Trong bài tập này vẫn sử dụng đệ quy để đáp ứng yêu cầu học tập.