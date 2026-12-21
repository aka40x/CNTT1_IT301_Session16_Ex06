# Phân tích và thiết kế: giỏ hàng Hasaki

- Họ tên: Trinh Huy Hoang
- Lớp: CNTT1
- Máy đo: Python 3.14.5 

## 1. Input / Output

Dòng sản phẩm có dạng `SKU xSỐ`: SKU 4 đến 10 chữ cái hoặc chữ số (không phân biệt hoa thường, được đổi sang in hoa),
số lượng là số nguyên từ 1 đến 50. Giỏ ban đầu: `{"SRM0101": 2, "TONER22": 1}`. Lỗi dữ liệu là `ValueError` ở hàm nghiệp vụ; `main.py` bắt và in `Lỗi: <thông báo>`.

| Chức năng | Dữ liệu nhập (kiểu) | Kết quả in ra khi hợp lệ | Thông báo trong các bẫy |
|---|---|---|---|
| 1. Xem giỏ | (không) | `SRM0101 x2, TONER22 x1` (theo thứ tự thêm lần đầu); giỏ rỗng in `Giỏ trống.` | (không có lỗi) |
| 2. Thêm sản phẩm (`add_item`) | `text: str`, ví dụ `srm0101 x3` | `Giỏ có SRM0101 x5.` | Bẫy 1: `srm0101 x3` cộng vào `SRM0101`, vẫn đứng đầu giỏ. Bẫy 2: `Lỗi: Mỗi sản phẩm tối đa 50 cái: SRM0101` (số lượng cũ giữ nguyên). Bẫy 4: `Lỗi: Dòng sản phẩm sai dạng: KEM x2` (thiếu x, SKU quá ngắn hoặc có ký tự lạ, số lượng 0, 51, thập phân, dòng rỗng). |
| 3. Bỏ sản phẩm (`remove_item`) | `sku_text: str` | `Đã bỏ 1 sản phẩm.` (in số lượng đã bỏ) | `Lỗi: Giỏ không có TONER22` |
| 4. Dán nhiều dòng (`merge_lines`) | `pasted: str`, các dòng cách nhau `;` | `Đã gộp 3 dòng. Giỏ có 4 sản phẩm.` | Bẫy 3: có dòng sai thì báo dòng sai đầu tiên (ví dụ `Lỗi: Dòng sản phẩm sai dạng: TONER22 x0`) và giỏ không đổi, kể cả các dòng đúng đứng trước. Tổng cộng dồn vượt 50 (kể cả do hai dòng trùng trong cùng lần dán) cũng bị từ chối cả lần. |
| 5. Đo bộ nhớ (`memory_report`) | `sizes: tuple[int]` (1.000, 10.000, 100.000) | Bảng `n \| list (byte) \| set (byte) \| dict (byte)` | (không có lỗi) |
| 6. Thoát | (không) | `Đã lưu giỏ hàng. Tạm biệt!` | Chọn ngoài 1 đến 6: `Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 6.` |
| Hiệu năng (Bẫy 5) | 100.000 lần `add_item` vào giỏ 20.000 sản phẩm | Xong dưới 2 giây | Đo trên máy mình khoảng 90 ms. |

## 2. Luồng chương trình

```text
cart = {"SRM0101": 2, "TONER22": 1}; lặp mãi:
    in menu; đọc lựa chọn (hết dữ liệu nhập thì coi như 6)
    thử:
        1 -> in các "SKU xSỐ" nối bằng ", " theo thứ tự trong dict
        2 -> đọc dòng; (sku, mới) = add_item(cart, dòng); in "Giỏ có SKU xMỚI."
        3 -> đọc SKU; n = remove_item(cart, sku); in "Đã bỏ n sản phẩm."
        4 -> đọc chuỗi; k = merge_lines(cart, chuỗi); in "Đã gộp k dòng. Giỏ có N sản phẩm."
        5 -> in tiêu đề rồi mỗi n một dòng "n | list | set | dict"
        6 -> in "Đã lưu giỏ hàng. Tạm biệt!"; thoát vòng lặp
        khác -> in "Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 6."
    nếu ValueError -> in "Lỗi: <thông báo>" rồi quay lại menu (không dừng chương trình)

parse_line(text):  bỏ khoảng trắng hai đầu; tách làm đúng 2 phần [SKU, xSỐ]; SKU 4-10 chữ/số ASCII;
                   phần 2 bắt đầu bằng x/X, phần còn lại toàn chữ số, giá trị 1..50; sai thì báo "Dòng sản phẩm sai dạng: <dòng>"
add_item:          (sku, qty) = parse_line; mới = cart.get(sku, 0) + qty; mới > 50 thì báo lỗi (chưa sửa gì);
                   cart[sku] = mới  (khóa có sẵn giữ vị trí cũ, khóa mới thêm vào cuối)
merge_lines:       bước 1: với từng dòng parse_line, cộng vào dict phụ "them", kiểm tra tổng (giỏ + them + dòng) <= 50; sai thì báo, chưa đụng cart
                   bước 2: mọi dòng đã đúng mới cộng "them" vào cart theo thứ tự xuất hiện
```

## 3. Số đo bộ nhớ trên máy của bạn

Đo bằng `sys.getsizeof` trên vùng chứa với n SKU khác nhau (không tính các chuỗi SKU bên trong). Máy mình (Python 3.13):

| n | list (byte) | set (byte) | dict (byte) |
|---|---|---|---|
| 1000 | 8856 | 32984 | 26032 |
| 10000 | 85176 | 524504 | 207616 |
| 100000 | 800984 | 4194520 | 3844864 |

Tỉ lệ so với list: set gấp khoảng 3,7 lần (n = 1.000), 6,2 lần (n = 10.000), 5,2 lần (n = 100.000); dict gấp khoảng 2,9; 2,4 và 4,8 lần.
Số liệu giống bảng mẫu của đề; bạn chạy chức năng 5 trên máy bạn rồi thay số nếu khác.

## 4. Dict so với list các cặp

**Vì sao dict vừa gộp trùng O(1) vừa giữ thứ tự thêm.** Dict băm khóa (SKU) nên `cart.get(sku)` và `cart[sku] = ...` tìm đúng ô trong O(1)
trung bình, không phải so sánh với từng sản phẩm. Từ Python 3.7 dict còn lưu các mục trong một mảng theo thứ tự chèn
(bảng băm chỉ giữ chỉ số trỏ vào mảng đó). Gán lại cho khóa đã có chỉ đổi giá trị tại mục cũ, không đổi vị trí; khóa mới được nối vào cuối.
Vì vậy sản phẩm trùng được cộng dồn mà vẫn đứng đúng chỗ thêm lần đầu.

**List các cặp:** mỗi lần thêm phải duyệt tìm SKU, O(m) với m là số sản phẩm đang có (không thấy thì duyệt hết rồi `append`).
Thêm L lần là O(L x m). Dict là O(1) trung bình mỗi lần, tổng O(L).

Đo thử (cùng `parse_line`, m sản phẩm khác nhau, thêm L lần, máy mình):

| m | L | list các cặp | dict |
|---|---|---|---|
| 2.000 | 10.000 | khoảng 344 ms | khoảng 9 ms |
| 4.000 | 20.000 | khoảng 1.239 ms | khoảng 17 ms |

Gấp đôi dữ liệu, list tăng khoảng 3,6 lần (xấp xỉ bình phương), dict tăng khoảng 2 lần (tuyến tính). Với bẫy 5 (L = 100.000, m = 20.000),
ngoại suy cho list các cặp ra hàng chục giây, còn dict chỉ khoảng 90 ms.

## 5. Đánh đổi bộ nhớ và tốc độ

Set tốn gấp khoảng 3,7 đến 6,2 lần list và dict gấp khoảng 2,4 đến 4,8 lần list (mục 3), vì bảng băm phải để trống một phần
ô để hạn chế va chạm. Dict nhẹ hơn set vì chỉ bảng chỉ số là thưa, còn các mục nằm sát nhau trong mảng.

Đánh đổi này đáng: giỏ lớn nhất ở đây là 100.000 sản phẩm, dict chiếm khoảng 3,8 MB (và `getsizeof` chưa tính các chuỗi SKU, mỗi
chuỗi 8 ký tự khoảng 49 byte, giống nhau ở cả ba cấu trúc, nên tỉ lệ thực tế còn gần 1 hơn). Vài MB là rất nhỏ so với bộ nhớ máy,
đổi lại mỗi lần thêm từ O(m) xuống O(1): giỏ sỉ vài nghìn dòng từ vài giây xuống vài chục mili giây. Chỉ nên giữ list khi dữ liệu rất nhỏ
hoặc chỉ cần duyệt tuần tự một lần và bộ nhớ thật sự là nút thắt.
