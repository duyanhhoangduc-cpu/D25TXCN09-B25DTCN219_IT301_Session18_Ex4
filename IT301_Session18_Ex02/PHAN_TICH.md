# Phân tích và thiết kế: thứ tự lên máy bay Vietjet

## 1. Input / Output

| Chức năng | Dữ liệu nhập (kiểu) | Kết quả in ra khi hợp lệ | Thông báo trong các bẫy |
|---|---|---|---|
| 1 xem thứ tự | chọn phím 1 | in từng khách theo thứ tự, hoặc Không còn khách chờ | không có dữ liệu nhập |
| 2 check-in | mã vé, nhóm, ghế | Đã check-in VJxxxx | mã sai, trùng mã, nhóm sai, ghế sai, trùng ghế |
| 3 mời khách | số k bằng chữ | Mời lên máy bay: mã cách nhau bằng dấu phẩy | k bằng 0, k quá số khách, k không phải số |
| 4 thoát | chọn phím 4 | Còn n khách chờ. Tạm biệt! | phím menu sai được báo riêng |

## 2. Luồng chương trình

Mã giả

1 khởi tạo danh sách từ make_passengers
2 in menu
3 đọc phím
4 nếu chọn 1 thì copy danh sách và sắp xếp bằng Insertion sort để xem
5 nếu chọn 2 thì đọc mã vé, nhóm, ghế rồi gọi check_in
6 nếu chọn 3 thì đọc k rồi gọi board để lấy khách đầu và xóa khỏi danh sách
7 nếu chọn 4 thì in số khách còn lại và thoát
8 nếu phím sai thì in lỗi menu
9 quay lại bước 2

Các dữ liệu viết khác kiểu được bỏ khoảng trắng và chuẩn hóa trước khi lưu

## 3. Khóa so sánh ba tiêu chí

Nhóm là khóa 1, thứ tự nhóm tăng là Hỗ trợ đặc biệt, SkyBoss, Thường

Trong cùng nhóm, hàng ghế lớn đứng trước hàng nhỏ

Cùng hàng thì chữ ghế A đến F đứng trước

Khóa so sánh: `(rank, -row, letter)`. rank tăng, row âm làm hàng lớn đứng trước, letter tăng theo thứ tự A đến F

## 4. Insertion sort: giải thuật, lưu đồ, chạy tay

Giải thuật từng bước

1 copy danh sách gốc để không làm thay dữ liệu
2 bắt đầu phần tử thứ 2, lấy ra phần tử cần chèn
3 so sánh khóa với phần tử trước
4 nếu khóa đang xét nhỏ hơn khóa trước thì dời phần tử trước sang phải
5 chèn phần tử đang xét vào vị trí trống
6 làm lại cho đến phần tử cuối

Lưu đồ đơn giản

bắt đầu -> copy danh sách -> i = 1 -> lấy current -> j = i - 1

-> current có khóa nhỏ hơn previous không

nếu có -> dời previous sang phải -> j giảm -> quay lại kiểm tra

nếu không -> chèn current -> i tăng -> đã hết danh sách không

nếu chưa hết quay lại lấy current, nếu hết thì kết thúc

Chạy tay 6 khách

Ban đầu: VJ1001 12C Thường, VJ1002 2A SkyBoss, VJ1003 31F Thường, VJ1004 18B Hỗ trợ đặc biệt, VJ1005 31A Thường, VJ1006 1C SkyBoss

i=1: VJ1002 chèn trước Thường của i=0 nhưng sau nhóm Hỗ trợ đặc biệt chưa có

i=2: VJ1003 Thường 31F chèn sau VJ1001 12C

i=3: VJ1004 Hỗ trợ đặc biệt chèn lên đầu

i=4: VJ1005 Thường 31A chèn trước VJ1003 31F

i=5: VJ1006 SkyBoss 1C chèn sau VJ1002 2A

Kết quả cuối: VJ1004, VJ1002, VJ1006, VJ1005, VJ1003, VJ1001