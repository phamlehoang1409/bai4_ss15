1. Chạy tay 13 lệnh put với mã cũ

Lệnh 1 TX1001: _size = 1, _capacity = 8, load_factor = 0, gọi _resize: Không
Lệnh 2 TX1002: _size = 2, _capacity = 8, load_factor = 0, gọi _resize: Không
Lệnh 3 TX1003: _size = 3, _capacity = 8, load_factor = 0, gọi _resize: Không
Lệnh 4 TX1004: _size = 4, _capacity = 8, load_factor = 0, gọi _resize: Không
Lệnh 5 TX1005: _size = 5, _capacity = 8, load_factor = 0, gọi _resize: Không
Lệnh 6 TX1006: _size = 6, _capacity = 8, load_factor = 0, gọi _resize: Không
Lệnh 7 TX1007: _size = 7, _capacity = 8, load_factor = 0, gọi _resize: Không
Lệnh 8 TX1008: _size = 24, _capacity = 32, load_factor = 0, gọi _resize: Có, mở rộng 2 lần lồng nhau 8 -> 16 -> 32
Lệnh 9 TX1009: _size = 25, _capacity = 32, load_factor = 0, gọi _resize: Không
Lệnh 10 TX1010: _size = 26, _capacity = 32, load_factor = 0, gọi _resize: Không
Lệnh 11 TX1011: _size = 27, _capacity = 32, load_factor = 0, gọi _resize: Không
Lệnh 12 TX1012: _size = 28, _capacity = 32, load_factor = 0, gọi _resize: Không
Lệnh 13 TX1013: _size = 29, _capacity = 32, load_factor = 0, gọi _resize: Không

2. Vì sao load_factor() chỉ trả 0 hoặc 1 và mở rộng ở tài xế thứ mấy?

- Do code dùng phép chia lấy phần nguyên //. Khi số cặp nhỏ hơn số ô thì ra 0, khi bằng số ô mới ra 1.
- Với điều kiện >= 0.75, bảng mở rộng lần đầu khi load_factor() bằng 1, tức ở tài xế thứ 8 vì 8 // 8 = 1.

3. Lỗi khi _resize() gọi self.put(...)

- Mỗi lệnh self.put(...) thấy bảng mới đang rỗng nên tưởng là mã mới và cộng thêm 1 vào _size.
- Sau lần mở rộng đầu tiên ở tài xế thứ 8, _size lên 24 gồm 8 cặp gốc cộng 8 lần ở bảng 16 ô cộng 8 lần ở bảng 32 ô.
- Chuỗi gọi lồng nhau: put(TX1008) -> _size = 8, _capacity = 8 -> gọi _resize() lên 16 ô và gọi lại put cho 8 cặp cũ -> tới cặp TX1004 thì _size = 16, _capacity = 16 -> gọi _resize() lần 2 lên 32 ô và gọi lại put cho 8 cặp -> kết thúc ở _size = 24, _capacity = 32.

4. Nếu chỉ sửa // thành / mà giữ nguyên _resize() gọi put()

Kết quả chạy lại:
Sau  6 tài xế: 32 ô, size 18, hệ số tải 0.5625
Sau  7 tài xế: 32 ô, size 19, hệ số tải 0.59375
Sau 13 tài xế: 64 ô, size 37, hệ số tải 0.578125
Lỗi còn lại: _size vẫn tăng sai là 18, 19, 37 và bảng mở rộng sớm, lồng nhau; 6 tài xế đã 32 ô, 13 tài xế đã 64 ô.

5. So sánh > 0.75 và >= 0.75

- Với >= 0.75, bảng 8 ô mở rộng ở tài xế thứ 6 vì 6 / 8 = 0.75.
- Với 1.000 tài xế khi đã sửa các lỗi khác, hai cách đều cho 2048 ô và 8 lần mở rộng.
- Dùng > 0.75: mở rộng ở tài xế 7, 13, 25, 49, 97, 193, 385, 769.
- Dùng >= 0.75: mở rộng ở tài xế 6, 12, 24, 48, 96, 192, 384, 768.

6. Sau khi sửa, với 100 tài xế

- Bảng mở rộng 5 lần, cuối cùng 256 ô.
- Mở rộng ở tài xế 7 lên 16 ô, 13 lên 32 ô, 25 lên 64 ô, 49 lên 128 ô, 97 lên 256 ô.
- Tổng số cặp băm lại: 7 + 13 + 25 + 49 + 97 = 191 cặp.

7. Năm bộ dữ liệu thử

1. 6 tài xế từ TX1001 đến TX1006: 8 ô, size 6, load_factor 0.75, tra đúng 6/6.
2. 7 tài xế từ TX1001 đến TX1007: 16 ô, size 7, load_factor 0.4375, tra đúng 7/7.
3. Cập nhật tên 1 tài xế TX1001 20 lần: 8 ô, size 1, trả về tên mới nhất.
4. 100 tài xế từ TX1001 đến TX1100: 256 ô, size 100, tra đúng 100/100, mọi cặp nằm đúng ô _index(code).
5. Tra mã không có TX9999: trả về None hoặc giá trị default.

8. Vì sao gấp đôi số ô thay vì cộng thêm 8 ô?

- Cộng thêm cố định 8 ô làm bảng mở rộng và băm lại liên tục khi dữ liệu lớn nên rất chậm. Gấp đôi giúp số lần mở rộng giảm mạnh.
- Với 1.000 tài xế ở ngưỡng > 0.75 từ 8 ô: gấp đôi mở rộng 8 lần, băm lại 1.538 cặp, cuối cùng 2048 ô; cộng thêm 8 ô mở rộng 166 lần, băm lại 83.332 cặp, cuối cùng 1336 ô.
