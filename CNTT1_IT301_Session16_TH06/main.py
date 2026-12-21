"""Chương trình menu dòng lệnh giỏ hàng Hasaki. Chạy: python main.py"""
from gio_hang import add_item, remove_item, merge_lines, memory_report

SIZES = (1000, 10000, 100000)


def show_menu():
    """Có sẵn. In menu chính."""
    print()
    print("===== HASAKI - GIỎ HÀNG =====")
    print("1. Xem giỏ")
    print("2. Thêm sản phẩm")
    print("3. Bỏ sản phẩm")
    print("4. Dán nhiều dòng từ bảng tính")
    print("5. Đo bộ nhớ list, set, dict")
    print("6. Thoát")


def xem_gio(cart):
    """Chức năng 1: in các sản phẩm theo thứ tự thêm lần đầu."""
    if not cart:
        print("Giỏ trống.")
    else:
        print(", ".join("%s x%d" % (sku, qty) for sku, qty in cart.items()))


def them_san_pham(cart):
    """Chức năng 2: thêm một sản phẩm (trùng thì cộng dồn)."""
    sku, qty = add_item(cart, input("Sản phẩm: "))
    print("Giỏ có %s x%d." % (sku, qty))


def bo_san_pham(cart):
    """Chức năng 3: bỏ một sản phẩm khỏi giỏ."""
    so_luong = remove_item(cart, input("SKU cần bỏ: "))
    print("Đã bỏ %d sản phẩm." % so_luong)


def dan_nhieu_dong(cart):
    """Chức năng 4: dán nhiều dòng cách nhau dấu chấm phẩy; có dòng lỗi thì giỏ không đổi."""
    so_dong = merge_lines(cart, input("Dán các dòng (cách nhau bằng dấu ;): "))
    print("Đã gộp %d dòng. Giỏ có %d sản phẩm." % (so_dong, len(cart)))


def do_bo_nho():
    """Chức năng 5: in bảng bộ nhớ của list, set, dict."""
    print("n | list (byte) | set (byte) | dict (byte)")
    for n, byte_list, byte_set, byte_dict in memory_report(SIZES):
        print("%d | %d | %d | %d" % (n, byte_list, byte_set, byte_dict))


def main():
    """Vòng lặp menu: đọc lựa chọn 1-6; lỗi dữ liệu in "Lỗi: <thông báo>"."""
    cart = {"SRM0101": 2, "TONER22": 1}                     # giỏ ban đầu
    while True:
        show_menu()
        try:
            choice = input("Chọn chức năng (1-6): ").strip()
        except EOFError:                                    # hết dữ liệu nhập: thoát gọn
            choice = "6"
        try:
            if choice == "1":
                xem_gio(cart)
            elif choice == "2":
                them_san_pham(cart)
            elif choice == "3":
                bo_san_pham(cart)
            elif choice == "4":
                dan_nhieu_dong(cart)
            elif choice == "5":
                do_bo_nho()
            elif choice == "6":
                print("Đã lưu giỏ hàng. Tạm biệt!")
                break
            else:
                print("Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 6.")
        except ValueError as error:                         # lỗi dữ liệu: báo rồi quay lại menu, không dừng chương trình
            print("Lỗi: " + str(error))
        except EOFError:                                    # cạn dữ liệu nhập giữa chừng: quay lại để thoát ở vòng sau
            print()


if __name__ == "__main__":
    main()
