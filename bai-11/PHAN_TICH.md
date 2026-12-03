# Phân tích và thiết kế: đọc số tiền người dùng nhập

## 1. Input / Output


| Hàm           | Đầu vào                   | Trả về khi hợp lệ                                           | Trả về trong các bẫy                                                                      |
| -------------- | ---------------------------- | --------------------------------------------------------------- | --------------------------------------------------------------------------------------------- |
| digits\_value  | Chuỗi digits (str)          | Số nguyên tương ứng (vd: "2024" -> 2024)                   | None nếu chuỗi rỗng hoặc có ký tự không phải chữ số                                |
| parse\_amount  | Chuỗi text (str)            | Số tiền nguyên sau khi bỏ khoảng trắng, "đ" và dấu "." | None nếu rỗng, sai định dạng nhóm 3 số (vd: ".500", "1.23.456"), hoặc có ký tự lạ |
| total\_amounts | Danh sách texts (list[str]) | Bộ (tổng tiền hợp lệ, số dòng lỗi)                      | (0, 0) nếu danh sách rỗng; đếm đủ số dòng lỗi nếu có phần tử không hợp lệ    |

## 2. Ba câu hỏi kiểm tra


| Câu hỏi         | digits\_value                                                                          | total\_amounts                                                                           |
| ----------------- | -------------------------------------------------------------------------------------- | ---------------------------------------------------------------------------------------- |
| Cơ sở           | Chuỗi rỗng trả về None; độ dài 1 trả về chữ số cuối (hoặc None nếu lỗi) | Danh sách rỗng trả về (0, 0)                                                         |
| Phần ghép       | prefix\_value \* 10 + last\_digit (trả về None nếu prefix\_value là None)          | Cộng dồn amount vào subtotal nếu hợp lệ, ngược lại tăng invalid\_count thêm 1 |
| Tiến về cơ sở | Cắt bỏ ký tự cuối (digits[:-1]), độ dài giảm 1 mỗi bước                    | Cắt bỏ phần tử đầu (texts[1:]), độ dài danh sách giảm 1 mỗi bước           |

## 3. Chạy tay digits_value("305"); None được truyền lên thế nào

* Chạy tay "305": gọi lồng nhau "305" -> "30" -> "3". Cơ sở "3" trả về 3, quay lên "30" thành 3 \* 10 + 0 = 30, quay lên "305" thành 30 \* 10 + 5 = 305.
* Truyền None (vd: "3a5"): tầng "3a" gặp 'a' nên trả về None ngay; tầng "3a5" nhận prefix\_value là None và trả thẳng None lên trên nhờ câu lệnh kiểm tra if prefix\_value is None.

## 4. Các bước của parse_amount

* Xóa khoảng trắng hai đầu, bỏ hậu tố "đ" (nếu có) rồi xóa khoảng trắng lần nữa.
* Nếu chuỗi rỗng -> trả về None.
* Nếu không có dấu "." -> gọi thẳng digits\_value(text).
* Nếu có dấu "." -> tách theo dấu ".", kiểm tra nhóm đầu dài 1–3 chữ số, các nhóm sau dài đúng 3 chữ số và đều hợp lệ.
* Nối các nhóm lại và chuyển thành số bằng digits\_value.

## 5. Bỏ chữ số cuối và bỏ chữ số đầu

* ỏ chữ số cuối (digits[:-1]) gọn hơn vì chỉ cần tính prefix\_value \* 10 + last\_digit.
* Nếu bỏ chữ số đầu (digits[1:]), phải nhân thêm lũy thừa của 10: first\_digit \* (10 \*\* (len(digits) - 1)) + suffix\_value.

## 6. Độ phức tạp

* digits\_value: thời gian O(n²), không gian O(n²) do cắt chuỗi digits[:-1] ở mỗi tầng (độ sâu ngăn xếp O(n)).
* parse\_amount: thời gian O(m²), không gian O(m²) (chi phối bởi digits\_value).
* total\_amounts: thời gian O(k² + k \* m²), không gian O(k² + m²) do sao chép danh sách texts[1:] và gọi parse\_amount k lần.
