"""Giỏ hàng Hasaki: gộp sản phẩm trùng, giữ thứ tự thêm, đo bộ nhớ list, set, dict."""
import sys

TOI_DA = 50          # mỗi sản phẩm tối đa 50 cái


def parse_line(text):
    """(SKU in hoa, số lượng) từ chuỗi "SKU xSỐ"; SKU 4 đến 10 chữ cái hoặc chữ số, số lượng 1 đến 50."""
    dong = text.strip()
    loi = ValueError("Dòng sản phẩm sai dạng: " + dong)
    tokens = dong.split()
    if len(tokens) != 2:                                    # phải đúng hai phần: SKU và xSỐ (dòng rỗng cũng sai)
        raise loi
    sku, qty_text = tokens
    if not (sku.isascii() and sku.isalnum() and 4 <= len(sku) <= 10):
        raise loi
    if qty_text[0] not in "xX":
        raise loi
    digits = qty_text[1:]
    if not (digits.isascii() and digits.isdigit()) or not 1 <= int(digits) <= TOI_DA:   # "2.5" không phải chữ số
        raise loi
    return sku.upper(), int(digits)


def add_item(cart, text):
    """Thêm vào giỏ (dict SKU -> số lượng, giữ thứ tự thêm lần đầu); trả (SKU, số lượng mới)."""
    sku, qty = parse_line(text)
    moi = cart.get(sku, 0) + qty                            # tra dict O(1) trung bình, không duyệt giỏ
    if moi > TOI_DA:
        raise ValueError("Mỗi sản phẩm tối đa 50 cái: " + sku)   # từ chối: chưa sửa gì nên số lượng cũ giữ nguyên
    cart[sku] = moi                                         # khóa đã có thì giữ vị trí cũ, khóa mới thì thêm vào cuối
    return sku, moi


def remove_item(cart, sku_text):
    """Bỏ sản phẩm khỏi giỏ; trả số lượng đã bỏ."""
    sku = sku_text.strip().upper()
    if sku not in cart:
        raise ValueError("Giỏ không có " + sku)
    return cart.pop(sku)


def merge_lines(cart, pasted):
    """Gộp nhiều dòng cách nhau dấu chấm phẩy vào giỏ; kiểm tra hết trước khi thêm (lỗi thì giỏ không đổi). Trả số dòng."""
    cac_dong = pasted.split(";")
    them = {}                                               # SKU -> số lượng sẽ cộng thêm, theo thứ tự xuất hiện
    for dong in cac_dong:                                   # bước 1: chỉ kiểm tra, không đụng tới cart
        sku, qty = parse_line(dong)
        tong = cart.get(sku, 0) + them.get(sku, 0) + qty
        if tong > TOI_DA:
            raise ValueError("Mỗi sản phẩm tối đa 50 cái: " + sku)
        them[sku] = them.get(sku, 0) + qty
    for sku, qty in them.items():                           # bước 2: mọi dòng đã đúng, mới ghi vào giỏ
        cart[sku] = cart.get(sku, 0) + qty
    return len(cac_dong)


def memory_report(sizes):
    """Mỗi n: (n, byte list, byte set, byte dict) của riêng vùng chứa với n SKU khác nhau (sys.getsizeof)."""
    rows = []
    for n in sizes:
        skus = ["HS%06d" % i for i in range(n)]             # n SKU khác nhau
        # getsizeof chỉ tính vùng chứa (bảng con trỏ/bảng băm), không tính các chuỗi SKU bên trong
        rows.append((n, sys.getsizeof(skus), sys.getsizeof(set(skus)), sys.getsizeof({sku: 1 for sku in skus})))
    return rows
